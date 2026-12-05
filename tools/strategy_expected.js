'use strict';
/*
 * 基本戦略の「答え」（4〜8デッキ）。トレーナー（index.html）とは別に、一般的な表から書き起こしたもの。
 * 使うところ: tools/test_strategy.js（トレーナーの判定と照合）、tools/house_edge.js（ルールごとの控除率の計算）。
 * トレーナーの判定を変えたら、ここも同じ考えで直す。
 */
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

module.exports = { expected, inR };
