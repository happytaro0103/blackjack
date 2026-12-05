#!/usr/bin/env node
'use strict';
/*
 * ハウスルールごとの控除率（基本戦略どおりに打ったとき、最初に賭けた額1あたりの平均の減り方）を
 * シミュレーションで出し、tools/house_edge.json に書く。トレーナーの実戦練習の「収支（理論）」が使う。
 *
 * ルール：デッキ数 4・6・8 × S17／H17 × スプリット後のダブルダウン あり／なし × サレンダー あり／なし
 *         × ダブルダウン 制限なし／9〜11のみ ＝ 48通り。
 * 共通：ピークあり、スプリットは1回まで、Aのスプリットは1枚ずつ、ブラックジャックは 3:2、インシュランスはしない、
 *       山札は残りが4分の1を切ったら混ぜ直す（トレーナーの実戦練習と同じ）。
 * 打ち方：tools/strategy_expected.js の基本戦略（トレーナーの答えと同じことを tools/test_strategy.js で確かめている）。
 *
 * 乱数の種を決めているので、何度作り直しても同じ数字になる。どのルールも同じ種で配る（同じカードの並びで比べるので、ルールによる差がぶれにくい）。作り直すのは、ルールや打ち方を変えたときだけ。
 * 使い方: node tools/house_edge.js   （1通り HANDS 回。数分かかる）
 */
const fs = require('fs');
const path = require('path');
const { expected } = require('./strategy_expected.js');

const HANDS = 30_000_000;
const SEED = 20261205;

// 決まった種の乱数（mulberry32）
function rng(seed) {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6D2B79F5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

// 合計（Aは11。21を超えたら1に）とソフトか
function total(cards) {
  let t = 0, aces = 0;
  for (const c of cards) { t += c; if (c === 11) aces++; }
  while (t > 21 && aces) { t -= 10; aces--; }
  return [t, aces > 0];
}

function play(r, decks, n, seed) {
  const R = rng(seed);
  const dv = v => (v === 11 ? 'A' : v);
  const one = [2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11];
  const full = [];
  for (let k = 0; k < 4 * decks; k++) full.push(...one);
  let shoe = [], top = 0;
  const cut = 52 * decks / 4;
  const shuffle = () => {
    shoe = full.slice();
    for (let i = shoe.length - 1; i > 0; i--) { const j = Math.floor(R() * (i + 1)); const t = shoe[i]; shoe[i] = shoe[j]; shoe[j] = t; }
    top = shoe.length;
  };
  const draw = () => shoe[--top];
  const das = r.das === 'yes', ls = r.surrender === 'yes', h17 = r.soft17 === 'H17', only911 = r.doubleRestriction === '9-11';
  // 判断：基本戦略の答えから、その場でできない手を次に良い手に置き換える
  function decide(cards, up, first, splitHand, canSplit) {
    const [t, soft] = total(cards);
    const two = cards.length === 2;
    let a;
    if (canSplit && two && cards[0] === cards[1]) a = expected('pair', dv(cards[0]), dv(up), r);
    else if (soft && t >= 13) a = expected('soft', t, dv(up), r);
    else if (soft) a = 'hit';   // ソフト12（A・Aをスプリットできないとき）
    else a = expected('hard', Math.max(5, t), dv(up), r);
    if (a === 'surrender' && !(first && ls)) a = t >= 17 ? 'stand' : (cards[0] === cards[1] && canSplit ? 'split' : 'hit');
    if (a === 'double') {
      const ok = two && (!splitHand || das) && (!only911 || (!soft && t >= 9 && t <= 11));
      if (!ok) a = soft && t >= 18 ? 'stand' : 'hit';
    }
    return a;
  }
  let sum = 0, sumSq = 0;
  shuffle();
  for (let i = 0; i < n; i++) {
    if (top < cut) shuffle();
    const p = [draw(), draw()];
    const d = [draw(), draw()];
    const up = d[0];
    const dBJ = total(d)[0] === 21, pBJ = total(p)[0] === 21;
    let net;
    if (dBJ || pBJ) net = dBJ ? (pBJ ? 0 : -1) : 1.5;
    else {
      const hands = [{ cards: p, bet: 1, split: false, sur: false }];
      for (let h = 0; h < hands.length; h++) {
        const H = hands[h];
        if (H.split && H.cards[0] === 11) continue;   // Aのスプリットは1枚ずつ
        for (;;) {
          if (total(H.cards)[0] >= 21) break;
          const first = hands.length === 1 && H.cards.length === 2;
          const a = decide(H.cards, up, first, H.split, hands.length === 1);
          if (a === 'stand') break;
          if (a === 'hit') { H.cards.push(draw()); continue; }
          if (a === 'double') { H.bet = 2; H.cards.push(draw()); break; }
          if (a === 'surrender') { H.sur = true; break; }
          // スプリット
          const c = H.cards[1];
          H.cards = [H.cards[0], draw()];
          H.split = true;
          hands.push({ cards: [c, draw()], bet: 1, split: true, sur: false });
          if (c === 11) break;
        }
      }
      let dt = total(d);
      if (hands.some(H => !H.sur && total(H.cards)[0] <= 21)) {
        while (dt[0] < 17 || (h17 && dt[0] === 17 && dt[1])) { d.push(draw()); dt = total(d); }
      }
      net = 0;
      for (const H of hands) {
        if (H.sur) { net -= 0.5; continue; }
        const pt = total(H.cards)[0];
        if (pt > 21 || (dt[0] <= 21 && pt < dt[0])) net -= H.bet;
        else if (dt[0] > 21 || pt > dt[0]) net += H.bet;
      }
    }
    sum += net; sumSq += net * net;
  }
  const mean = sum / n;
  return { edge: -mean, se: Math.sqrt((sumSq / n - mean * mean) / n) };
}

const out = { hands: HANDS, seed: SEED, edges: {} };
for (const decks of [4, 6, 8]) for (const soft17 of ['S17', 'H17']) for (const das of ['yes', 'no']) for (const surrender of ['yes', 'no']) for (const doubleRestriction of ['any', '9-11']) {
  const r = { soft17, das, surrender, doubleRestriction };
  const key = [decks, soft17, das === 'yes' ? 'DAS' : 'NDAS', surrender === 'yes' ? 'LS' : 'NS', doubleRestriction === 'any' ? 'DA2' : 'D911'].join('_');
  const res = play(r, decks, +(process.env.HANDS || HANDS), SEED);
  out.edges[key] = +res.edge.toFixed(5);
  console.log(key, (res.edge * 100).toFixed(3) + '%', '±' + (res.se * 100).toFixed(3) + '%');
}
if (!process.env.HANDS) fs.writeFileSync(path.join(__dirname, 'house_edge.json'), JSON.stringify(out, null, 1) + '\n');
