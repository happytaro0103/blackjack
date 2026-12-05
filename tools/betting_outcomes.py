"""1回の勝負の結果（いくら増減したか）の割合を計算して、tools/betting_outcomes.json に書く。
記事「賭ける額の決め方を比べる」のシミュレーション（betting_sim.py）が、この割合から勝負の結果を引く。

ルール：トレーナーの初期設定と同じ（6デッキ・S17・スプリット後のダブルダウンあり・サレンダーなし・
どの2枚でもダブルダウン・ピークあり・スプリットは1回まで・Aのスプリットは1枚ずつ・ブラックジャックは 3:2・インシュランスはしない）。
山札は6デッキで、残りが4分の1を切ったら混ぜ直す（トレーナーの実戦練習と同じ）。

持ち点が足りずにダブルダウン・スプリットができない場面のために、足せる額の上限（cap＝最初の額の何倍まで場に出せるか）ごとにも作る。
cap 1 はダブルダウン・スプリットなし、2 と 3 はその額まで、4 は制限なし（スプリットして両方ダブルダウンしても4倍）。
できないときは基本戦略の次の手（ダブルダウンの代わりにヒット、ソフト18はスタンド、ペアは合計の手として打つ）。

打ち方は2つ：
  basic  … 基本戦略どおり（トレーナーの答えと同じ）
  dealer … ディーラーと同じ（17以上でスタンド、ダブルダウン・スプリットはしない）

結果は「最初に賭けた額を1としたときの増減」（例：ダブルダウンで勝つと +2、ブラックジャックは +1.5）。
乱数の種を決めているので、何度作り直しても同じ数字になる。作り直すのは、ルールや打ち方を変えたときだけ（数分かかる）。
使い方: python3 tools/betting_outcomes.py
"""
import json, os, random

HANDS = {"basic": 20_000_000, "basic_cap1": 4_000_000, "basic_cap2": 4_000_000, "basic_cap3": 4_000_000, "dealer": 4_000_000}
SEED = 20261205
DECKS = 6
NS = os.path.dirname(os.path.abspath(__file__))


def total(cards):
    """合計と、Aを11と数えているか（ソフト）"""
    t = sum(cards)
    aces = cards.count(11)
    while t > 21 and aces:
        t -= 10
        aces -= 1
    return t, aces > 0


def basic(cards, up, can_double, can_split):
    """基本戦略（6デッキ・S17・DASあり・サレンダーなし）。h / s / d / p"""
    if can_split and cards[0] == cards[1]:
        v = cards[0]
        if v == 11 or v == 8:
            return "p"
        if v == 9 and up in (2, 3, 4, 5, 6, 8, 9):
            return "p"
        if v == 7 and up <= 7:
            return "p"
        if v == 6 and up <= 6:
            return "p"
        if v == 4 and up in (5, 6):
            return "p"
        if v in (2, 3) and up <= 7:
            return "p"
    t, soft = total(cards)
    if soft:
        if t >= 19:
            return "s"
        if t == 18:
            if 3 <= up <= 6:
                return "d" if can_double else "s"
            return "s" if up in (2, 7, 8) else "h"
        if (t == 17 and 3 <= up <= 6) or (t in (15, 16) and 4 <= up <= 6) or (t in (13, 14) and up in (5, 6)):
            return "d" if can_double else "h"
        return "h"
    if t >= 17:
        return "s"
    if t >= 13:
        return "s" if up <= 6 else "h"
    if t == 12:
        return "s" if 4 <= up <= 6 else "h"
    if (t == 11 and up <= 10) or (t == 10 and up <= 9) or (t == 9 and 3 <= up <= 6):
        return "d" if can_double else "h"
    return "h"


def like_dealer(cards, up, can_double, can_split):
    return "s" if total(cards)[0] >= 17 else "h"


def main():
    rng = random.Random(SEED)
    one = [2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11] * 4
    out = {}
    for name, play, cap in (("basic", basic, 4), ("basic_cap1", basic, 1), ("basic_cap2", basic, 2), ("basic_cap3", basic, 3), ("dealer", like_dealer, 1)):
        shoe = []
        counts = {}
        for _ in range(HANDS[name]):
            if len(shoe) < 52 * DECKS // 4:
                shoe = one * DECKS
                rng.shuffle(shoe)
            draw = shoe.pop
            p = [draw(), draw()]
            d = [draw(), draw()]
            up = d[0]
            d_bj = total(d)[0] == 21
            p_bj = total(p)[0] == 21
            if d_bj or p_bj:
                # ピーク：ディーラーがブラックジャックなら、その場で終わる
                net, stake = (0 if p_bj else -1) if d_bj else 1.5, 1
            else:
                hands = [[p, 1, False]]   # [カード, 賭けた額, スプリットした手か]
                i = 0
                while i < len(hands):
                    h = hands[i]
                    cards = h[0]
                    if h[2] and cards[0] == 11:   # Aのスプリットは1枚ずつ
                        i += 1
                        continue
                    while True:
                        if total(cards)[0] >= 21:
                            break
                        two = len(cards) == 2
                        room = sum(x[1] for x in hands) < cap   # もう1単位（最初の額のぶん）を足せるか
                        a = play(cards, up, two and room, two and room and len(hands) == 1)
                        if a == "s":
                            break
                        if a == "h":
                            cards.append(draw())
                        elif a == "d":
                            h[1] = 2
                            cards.append(draw())
                            break
                        else:   # スプリット
                            c = cards[1]
                            cards[1:] = [draw()]
                            h[2] = True
                            hands.append([[c, draw()], 1, True])
                            if c == 11:
                                break
                    i += 1
                # ディーラーの番（バーストしていない手が残っているときだけ引く）
                live = [h for h in hands if total(h[0])[0] <= 21]
                dt = total(d)[0]
                if live:
                    while dt < 17:
                        d.append(draw())
                        dt = total(d)[0]
                net, stake = 0, 0
                for cards, bet, _ in hands:
                    stake += bet
                    pt = total(cards)[0]
                    if pt > 21 or (dt <= 21 and pt < dt):
                        net -= bet
                    elif dt > 21 or pt > dt:
                        net += bet
            key = f"{net:g}|{stake}"
            counts[key] = counts.get(key, 0) + 1
        n = HANDS[name]
        out[name] = {"hands": n, "edge": -sum(float(k.split("|")[0]) * v for k, v in counts.items()) / n,
                     "outcomes": [[float(k.split("|")[0]), int(k.split("|")[1]), v] for k, v in sorted(counts.items(), key=lambda kv: float(kv[0].split("|")[0]))]}
        print(name, f"edge={out[name]['edge']:.3%}", len(counts), "kinds")
    with open(os.path.join(NS, "betting_outcomes.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
