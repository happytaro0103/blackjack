#!/usr/bin/env node
/*
 * ブラックジャック版とバカラ版の見た目のずれを見つける道具。
 * 同じ役割の部品（メニュー・設定・上段・フッターなど）の表示の値（色・背景・枠・角の丸み・不透明度・
 * 文字の大きさ・太さ・行の高さ）を、両方のアプリから取り出して比べ、違いを一覧にする。
 *
 * 使い方（ブラックジャック版のリポジトリの一番上で）:
 *   node tools/compare_baccarat.js [バカラ版のフォルダ]
 *   （フォルダを省くと ../baccarat-trainer、なければ ../happytaro0103/baccarat-trainer を探す）
 * 必要なもの: Node.js、Playwright（npm i playwright と、そのブラウザ）、バカラ版のリポジトリ。
 * 結果: 違いが0件なら「OK」（終了コード 0）。違いがあれば一覧を出す（終了コード 1）。
 *
 * 比べる部品を足すとき: 下の PARTS に [名前, 画面, ブラックジャック版のセレクタ, バカラ版のセレクタ] を足す。
 * ゲームの違いで合わせない部品は、ここに入れない（理由は仕様書の「目的」に書く）。
 */
'use strict';
const http = require('http');
const fs = require('fs');
const path = require('path');

const BJ = path.join(__dirname, '..');
const BAC = [process.argv[2], path.join(BJ, '..', 'baccarat-trainer'), path.join(BJ, '..', 'happytaro0103', 'baccarat-trainer'), '/home/user/happytaro0103/baccarat-trainer']
  .filter(Boolean).find(p => fs.existsSync(path.join(p, 'index.html')));

// 画面: menu（メニュー）、settings（設定）
const PARTS = [
  ['ページの背景', 'menu', 'body', 'body'],
  ['サイト名', 'menu', 'h1', 'h1'],
  ['サイト名の親ページへのリンク', 'menu', 'h1 .site-parent', 'h1 .site-parent'],
  ['歯車（設定）', 'menu', '.menu-gear', '.menu-gear'],
  ['歯車の絵', 'menu', '.menu-gear .gear-ico', '.menu-gear .gear-ico', ['width', 'height']],
  ['成績の枠', 'menu', '.stat-card', '.stat-card'],
  ['成績の大きい数字', 'menu', '.stat-card .stat b', '.stat-card .stat b'],
  ['成績の見出し', 'menu', '.stat-card .stat span', '.stat-card .stat span'],
  ['成績の内訳の行', 'menu', '.stat-sub', '.stat-sub'],
  ['大きいボタン（判断練習）', 'menu', '.menu-buttons > .menu-btn:not(.secondary)', '.menu-buttons > .menu-btn:not(.secondary)'],
  ['小さいボタン', 'menu', '.menu-btn.secondary', '.menu-btn.secondary'],
  ['ボタンの説明', 'menu', '.menu-btn.secondary .menu-btn-sub', '.menu-btn.secondary .menu-btn-sub'],
  ['入門・使い方のリンク', 'menu', '.info-link', '.info-link'],
  ['注意書き', 'menu', '.disclaimer', '.disclaimer'],
  ['フッター', 'menu', 'footer', 'footer'],
  ['フッターのリンク', 'menu', 'footer a', 'footer a'],
  ['上段の戻るボタン', 'settings', '.view.active .back-btn', '.view.active .back-btn'],
  ['上段の画面名', 'settings', '#crumbCur', '#crumbCur'],   // 画面名は右の札ではなく、上段の3つめ（BJ PR #127）
  ['設定の見出し', 'settings', '.view.active .settings-title', '.view.active .settings-title'],
  ['設定の枠', 'settings', '.view.active .settings-card', '.view.active .settings-card'],
  ['設定の項目名', 'settings', '.view.active .rule-label', '.view.active .rule-label'],
  ['設定の説明文', 'settings', '.view.active .rule-note', '.view.active .rule-note'],
  ['切り替えの枠', 'settings', '.view.active .toggle-group', '.view.active .toggle-group'],
  ['切り替え（選んでいない）', 'settings', '.view.active .toggle-btn:not(.active)', '.view.active .toggle-btn:not(.active)'],
  ['切り替え（選んでいる）', 'settings', '.view.active .toggle-btn.active', '.view.active .toggle-btn.active'],
];
const PROPS = ['color', 'backgroundColor', 'backgroundImage', 'borderTopColor', 'borderTopWidth', 'borderRadius', 'opacity', 'fontSize', 'fontWeight', 'lineHeight', 'boxShadow'];

function serve(root) {
  const types = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css', '.png': 'image/png', '.json': 'application/json', '.webmanifest': 'application/manifest+json', '.svg': 'image/svg+xml' };
  const srv = http.createServer((req, res) => {
    let p = decodeURIComponent(req.url.split('?')[0]);
    if (p.endsWith('/')) p += 'index.html';
    const f = path.join(root, p);
    if (!f.startsWith(root) || !fs.existsSync(f)) { res.writeHead(404); res.end(); return; }
    res.writeHead(200, { 'Content-Type': types[path.extname(f)] || 'application/octet-stream' });
    fs.createReadStream(f).pipe(res);
  });
  return new Promise(ok => srv.listen(0, '127.0.0.1', () => ok(srv)));
}

async function collect(browser, root, which) {
  const srv = await serve(root);
  const page = await browser.newPage({ viewport: { width: 393, height: 852 }, isMobile: true, hasTouch: true });
  await page.route(/googlesyndication|google-analytics|googletagmanager/, r => r.abort());
  await page.addInitScript(() => {
    try {
      for (const k of ['bjLang', 'bacLang']) localStorage.setItem(k, 'ja');
      const t = { tutorial: { done: [], dismissed: true, resumeOff: true } };
      localStorage.setItem('bjTrainerState_v1', JSON.stringify(t));
      localStorage.setItem('baccaratTrainerState_v1', JSON.stringify(t));
    } catch (e) {}
  });
  await page.goto('http://127.0.0.1:' + srv.address().port + '/');
  await page.waitForTimeout(500);
  await page.evaluate(() => document.querySelectorAll('.tut-pop, .modal-overlay').forEach(e => e.classList.remove('show')));
  const grab = (sels) => page.evaluate(({ sels, PROPS }) => {
    const out = {};
    for (const [name, sel] of sels) {
      const el = [...document.querySelectorAll(sel)].find(e => e.offsetParent || getComputedStyle(e).position === 'fixed' || (e instanceof SVGElement && e.getBoundingClientRect().width > 0));
      if (!el) { out[name] = null; continue; }
      const cs = getComputedStyle(el), o = {};
      for (const p of PROPS) o[p] = cs[p];
      o.width = Math.round(el.getBoundingClientRect().width) + 'px';
      o.height = Math.round(el.getBoundingClientRect().height) + 'px';
      // 見た目に出ない値は比べないための印（文字を直接持たない入れ物の文字の大きさ、背景も枠もない部品の角の丸み）
      o._text = [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
      o._box = cs.backgroundColor !== 'rgba(0, 0, 0, 0)' || cs.backgroundImage !== 'none' || parseFloat(cs.borderTopWidth) > 0;
      out[name] = o;
    }
    return out;
  }, { sels, PROPS });
  const idx = which === 'bj' ? 2 : 3;
  const res = {};
  Object.assign(res, await grab(PARTS.filter(p => p[1] === 'menu').map(p => [p[0], p[idx]])));
  await page.click(which === 'bj' ? '#btnGoRules' : '#btnGoSettings');
  await page.waitForTimeout(400);
  Object.assign(res, await grab(PARTS.filter(p => p[1] === 'settings').map(p => [p[0], p[idx]])));
  await page.close();
  srv.close();
  return res;
}

(async () => {
  if (!BAC) { console.error('バカラ版のフォルダが見つかりません（node tools/compare_baccarat.js <フォルダ>）'); process.exit(2); }
  let chromium;
  try { ({ chromium } = require('playwright')); }
  catch (e) { console.error('Playwright が見つかりません（npm i playwright を実行してください）'); process.exit(2); }
  const browser = await chromium.launch();
  const a = await collect(browser, BJ, 'bj');
  const b = await collect(browser, BAC, 'bac');
  await browser.close();
  const diffs = [];
  const near = (x, y) => { const m = /^([\d.]+)px$/, u = m.exec(x), v = m.exec(y); return u && v && Math.abs(u[1] - v[1]) < 0.5; };   // 0.5px 未満の差（画面幅に比例する大きさの丸めの差）は同じとみなす
  for (const [name, , , , extra] of PARTS) {
    if (!a[name] || !b[name]) { diffs.push(`${name}: 部品が見つからない（ブラックジャック版=${a[name] ? 'あり' : 'なし'}、バカラ版=${b[name] ? 'あり' : 'なし'}）`); continue; }
    const text = a[name]._text || b[name]._text, box = a[name]._box || b[name]._box;
    for (const p of PROPS.concat(extra || [])) {
      if (!text && (p === 'fontSize' || p === 'fontWeight' || p === 'lineHeight' || p === 'color')) continue;
      if (!box && p === 'borderRadius') continue;
      if (a[name][p] === b[name][p] || near(a[name][p], b[name][p])) continue;
      diffs.push(`${name} の ${p}: ブラックジャック版=${a[name][p]}　バカラ版=${b[name][p]}`);
    }
  }
  if (diffs.length) {
    console.log(`違い: ${diffs.length}件（${PARTS.length}部品 × ${PROPS.length}項目を比較。バカラ版: ${BAC}）`);
    diffs.forEach(d => console.log('  ' + d));
    process.exit(1);
  }
  console.log(`OK: ${PARTS.length}部品 × ${PROPS.length}項目を比べ、違いはありませんでした`);
})().catch(e => { console.error(e); process.exit(2); });
