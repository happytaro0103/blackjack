#!/usr/bin/env node
/*
 * ブラックジャック（ゲーム学習トレーナー）の自動の試験（コマンド1つで回す）。
 *
 * 1. トレーナー（index.html）の判定関数を、ハウスルールの全16通り × ハード・ソフト・ペアの全マスで、
 *    この試験の中に書いた「基本戦略の表（4〜8デッキ）」と照合する。
 * 2. 解説ページの基本戦略表（tools/chart_page.py）の表が、トレーナーの判定と一致するかを照合する
 *    （ページの表は S17・DASあり・サレンダーなし・ダブルダウン制限なし）。
 * 3. トレーナーの自己試験（runSelfTest）で、全マスに行動と理由の文章があるかを確かめる。
 *
 * 使い方（リポジトリの一番上で）:
 *   node tools/test_strategy.js
 * 必要なもの: Node.js、Python 3、Playwright（npm i playwright と、そのブラウザ）。
 * 結果: すべて合えば「OK」で終わり（終了コード 0）。食い違いがあれば一覧を出して終了コード 1。
 *
 * 表を直すとき: 下の expected() は、トレーナーとは別に書いた「答え」。トレーナーの判定を変えたら、
 * ここも同じ考えで直す（片方だけ直すと、この試験が食い違いを知らせる）。
 */
'use strict';
const http = require('http');
const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');

const ROOT = path.join(__dirname, '..');
const DEALER = [2, 3, 4, 5, 6, 7, 8, 9, 10, 'A'];
const HARD = [5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20];
const SOFT = [13, 14, 15, 16, 17, 18, 19, 20];
const PAIRS = ['A', 2, 3, 4, 5, 6, 7, 8, 9, 10];

const inR = (d, lo, hi) => d !== 'A' && d >= lo && d <= hi;

// ---- 答え（4〜8デッキの基本戦略。トレーナーとは別に、一般的な表から書き起こしたもの） ----
// r = { soft17:'S17'|'H17', das:'yes'|'no', surrender:'yes'|'no', doubleRestriction:'any'|'9-11' }
function expected(cat, v, d, r) {
  const h17 = r.soft17 === 'H17', das = r.das === 'yes', ls = r.surrender === 'yes';
  // ダブルダウン：制限が「9〜11のみ」のとき、ソフトの手は2枚の合計が13以上なのでできない
  const softDouble = (orStand) => r.doubleRestriction === 'any' ? 'double' : (orStand ? 'stand' : 'hit');
  if (cat === 'hard') {
    if (v <= 8) return 'hit';
    if (v === 9) return inR(d, 3, 6) ? 'double' : 'hit';
    if (v === 10) return inR(d, 2, 9) ? 'double' : 'hit';
    if (v === 11) return (d !== 'A' || h17) ? 'double' : 'hit';
    if (v === 12) return inR(d, 4, 6) ? 'stand' : 'hit';
    if (v <= 16) {
      if (ls) {
        if (v === 16 && (d === 9 || d === 10 || d === 'A')) return 'surrender';
        if (v === 15 && d === 10) return 'surrender';
        if (v === 15 && d === 'A' && h17) return 'surrender';
      }
      return inR(d, 2, 6) ? 'stand' : 'hit';
    }
    if (v === 17 && ls && h17 && d === 'A') return 'surrender';
    return 'stand';
  }
  if (cat === 'soft') {
    if (v === 13 || v === 14) return inR(d, 5, 6) ? softDouble(false) : 'hit';
    if (v === 15 || v === 16) return inR(d, 4, 6) ? softDouble(false) : 'hit';
    if (v === 17) return inR(d, 3, 6) ? softDouble(false) : 'hit';
    if (v === 18) {
      if (inR(d, 3, 6) || (h17 && d === 2)) return softDouble(true);
      if (d === 2 || d === 7 || d === 8) return 'stand';
      return 'hit';
    }
    if (v === 19) return (h17 && d === 6) ? softDouble(true) : 'stand';
    return 'stand';
  }
  // ペア
  if (v === 'A') return 'split';
  if (v === 10) return 'stand';
  if (v === 9) return (d === 7 || d === 10 || d === 'A') ? 'stand' : 'split';
  if (v === 8) return (ls && h17 && d === 'A') ? 'surrender' : 'split';
  if (v === 7) return inR(d, 2, 7) ? 'split' : 'hit';
  if (v === 6) return (das ? inR(d, 2, 6) : inR(d, 3, 6)) ? 'split' : 'hit';
  if (v === 5) return expected('hard', 10, d, r);
  if (v === 4) return (das && inR(d, 5, 6)) ? 'split' : 'hit';
  return (das ? inR(d, 2, 7) : inR(d, 4, 7)) ? 'split' : 'hit';   // 2・2、3・3
}

// ---- 解説ページの基本戦略表（chart_page.py）を取り出す ----
function chartPageTable() {
  const py = [
    'import json, sys', 'sys.path.insert(0, "tools")', 'import chart_page as c',
    'D = [2,3,4,5,6,7,8,9,10,"A"]',
    'out = {"hard": {t: [c.hard(t, d) for d in D] for t in range(5, 21)},',
    '       "soft": {t: [c.soft(t, d) for d in D] for t in range(13, 21)},',
    '       "pair": {str(r): [c.pair(r, d) for d in D] for r in ["A",2,3,4,5,6,7,8,9,10]}}',
    'print(json.dumps(out))'].join('\n');
  return JSON.parse(execFileSync('python3', ['-c', py], { cwd: ROOT, encoding: 'utf8' }));
}
const LETTER = { H: 'hit', S: 'stand', D: 'double', P: 'split', R: 'surrender' };

// ---- トレーナーを開くための小さなサーバー ----
function serve() {
  const types = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css', '.png': 'image/png', '.json': 'application/json', '.webmanifest': 'application/manifest+json' };
  const srv = http.createServer((req, res) => {
    let p = decodeURIComponent(req.url.split('?')[0]);
    if (p.endsWith('/')) p += 'index.html';
    const f = path.join(ROOT, p);
    if (!f.startsWith(ROOT) || !fs.existsSync(f)) { res.writeHead(404); res.end(); return; }
    res.writeHead(200, { 'Content-Type': types[path.extname(f)] || 'application/octet-stream' });
    fs.createReadStream(f).pipe(res);
  });
  return new Promise(ok => srv.listen(0, '127.0.0.1', () => ok(srv)));
}

(async () => {
  let chromium;
  try { ({ chromium } = require('playwright')); }
  catch (e) { console.error('Playwright が見つかりません（npm i playwright を実行してください）'); process.exit(2); }

  const srv = await serve();
  const url = 'http://127.0.0.1:' + srv.address().port + '/';
  const browser = await chromium.launch();
  const page = await browser.newPage();
  const pageErrors = [];
  page.on('pageerror', e => pageErrors.push(e.message));
  await page.route(/googlesyndication|google-analytics|googletagmanager/, r => r.abort());
  await page.goto(url);
  await page.waitForFunction(() => typeof correctActionForHard === 'function');

  const fails = [];
  let checked = 0;

  // 1. 全ルール × 全マス
  const combos = [];
  for (const soft17 of ['S17', 'H17']) for (const das of ['yes', 'no']) for (const surrender of ['yes', 'no']) for (const doubleRestriction of ['any', '9-11'])
    combos.push({ soft17, das, surrender, doubleRestriction });
  const got = await page.evaluate(({ combos, D, HARD, SOFT, PAIRS }) => {
    const saved = Object.assign({}, rules), out = [];
    for (const r of combos) {
      Object.assign(rules, r);
      for (const t of HARD) for (const d of D) out.push({ r, cat: 'hard', v: t, d, a: correctActionForHard(t, d).action });
      for (const t of SOFT) for (const d of D) out.push({ r, cat: 'soft', v: t, d, a: correctActionForSoft(t, d).action });
      for (const p of PAIRS) for (const d of D) out.push({ r, cat: 'pair', v: p, d, a: correctActionForPair(p, d).action });
    }
    Object.assign(rules, saved);
    return out;
  }, { combos, D: DEALER, HARD, SOFT, PAIRS });
  const name = { hard: 'ハード', soft: 'ソフト', pair: 'ペア' };
  for (const g of got) {
    checked++;
    const want = expected(g.cat, g.v, g.d, g.r);
    if (g.a !== want) fails.push(`[1] ${name[g.cat]} ${g.v} 対 ${g.d}（${g.r.soft17}・DAS${g.r.das}・LS${g.r.surrender}・制限${g.r.doubleRestriction}）: トレーナー=${g.a} 表=${want}`);
  }

  // 2. 解説ページの表とトレーナー（S17・DASあり・サレンダーなし・制限なし）
  const chart = chartPageTable();
  const base = { soft17: 'S17', das: 'yes', surrender: 'no', doubleRestriction: 'any' };
  for (const g of got) {
    if (JSON.stringify(g.r) !== JSON.stringify(base)) continue;
    const row = chart[g.cat] && chart[g.cat][String(g.v)];
    if (!row) continue;
    checked++;
    const want = LETTER[row[DEALER.indexOf(g.d)]];
    if (g.a !== want) fails.push(`[2] 解説ページの表 ${name[g.cat]} ${g.v} 対 ${g.d}: トレーナー=${g.a} ページ=${want}`);
  }

  // 3. トレーナーの自己試験（全マスに行動と理由の文章がある）
  const selfErrors = await page.evaluate(() => runSelfTest());
  checked++;
  selfErrors.forEach(e => fails.push('[3] 自己試験: ' + e));
  if (pageErrors.length) pageErrors.forEach(e => fails.push('[ページのエラー] ' + e));

  await browser.close();
  srv.close();

  if (fails.length) {
    console.log(`NG: ${fails.length}件の食い違い（${checked}件を照合）`);
    fails.slice(0, 60).forEach(f => console.log('  ' + f));
    if (fails.length > 60) console.log(`  …ほか ${fails.length - 60}件`);
    process.exit(1);
  }
  console.log(`OK: ${checked}件を照合し、食い違いはありませんでした（ハウスルール16通り × ハード・ソフト・ペアの全マス、解説ページの表、自己試験）`);
})().catch(e => { console.error(e); process.exit(2); });
