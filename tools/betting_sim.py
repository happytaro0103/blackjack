"""賭ける額の決め方を比べるシミュレーション。記事「賭ける額の決め方を比べる」の表と線のグラフの数字を作り、
tools/betting_sim.json に書く（build_pages.py はこのファイルを読むだけ。計算に1〜2分かかるため）。

条件（バカラ版と同じ）：持ち点100から、1回目は5単位。50000人がそれぞれ200回賭ける。
1回の勝負の結果は betting_outcomes.json の割合から引く（基本戦略どおりに打ったときの結果。ダブルダウン・スプリット・3:2 を含む）。
勝ち（増えた）・負け（減った）で次の額を決め、引き分けは次も同じ額。持ち点が足りないときは残りを全部賭け、0になったらそこで終わり。
持ち点が足りずにダブルダウン・スプリットの分を足せないときは、それをしない打ち方の結果（basic_cap1〜3）から引く。
「賭けた合計」は最初に賭けた額の合計（ダブルダウン・スプリットで足した分は入れない。ハウスエッジもこの決め方）。
乱数の種を決めているので、何度作り直しても同じ数字になる。
使い方: python3 tools/betting_sim.py（betting_outcomes.json を作り直したら、これも作り直す）
"""
import bisect, json, os, random

START, BASE, ROUNDS, PEOPLE, SAMPLE = 100, 5, 200, 50000, 20
SEED = 20261205
NS = os.path.dirname(os.path.abspath(__file__))


def _flat(s, win):
    return BASE


def _mart(s, win):
    return BASE if win else s["bet"] * 2


def _parlay(s, win):
    if not win:
        s["k"] = 0
        return BASE
    s["k"] += 1
    if s["k"] >= 3:
        s["k"] = 0
        return BASE
    return s["bet"] * 2


def _dalembert(s, win):
    return max(BASE, s["bet"] - BASE) if win else s["bet"] + BASE


def _cocomo(s, win):
    # 負けたら、前の2回の額を足した額（5, 5, 10, 15, 25, …）。勝ったら最初の額に戻す
    if win:
        s["prev"] = 0
        return BASE
    nxt = s["bet"] + s["prev"] if s["prev"] else BASE
    s["prev"] = s["bet"]
    return nxt


def _1326(s, win):
    steps = [1, 3, 2, 6]
    if not win:
        s["k"] = 0
    else:
        s["k"] = (s["k"] + 1) % 4
    return BASE * steps[s["k"]]


# (名前, 決め方, 打ち方)。最後の1つは、打ち方の違いを見るための「フラットベット＋ディーラーと同じ打ち方」
SYSTEMS = [("flat", _flat, "basic"), ("martingale", _mart, "basic"), ("parlay", _parlay, "basic"),
           ("dalembert", _dalembert, "basic"), ("cocomo", _cocomo, "basic"), ("1326", _1326, "basic"),
           ("flat_dealer", _flat, "dealer")]


def simulate():
    src = json.load(open(os.path.join(NS, "betting_outcomes.json"), encoding="utf-8"))
    rng = random.Random(SEED)
    out = {}
    for key, rule, play in SYSTEMS:
        # 足せる額の上限（最初の額の何倍まで）ごとの、結果と累積の割合
        tables = {}
        for cap in (1, 2, 3, 4):
            name = play if play == "dealer" or cap == 4 else f"{play}_cap{cap}"
            oc = src[name]["outcomes"]
            cum, acc = [], 0
            for o in oc:
                acc += o[2]
                cum.append(acc)
            tables[cap] = ([o[0] for o in oc], cum, acc)
        finals, paths, wager = [], [], 0
        for i in range(PEOPLE):
            s = {"bet": BASE, "k": 0, "prev": 0}
            pts, nxt = START, BASE
            path = [pts] if i < 200 else None
            for _ in range(ROUNDS):
                if pts > 0:
                    s["bet"] = b = min(nxt, pts)
                    wager += b
                    nets, cum, total = tables[min(4, int(pts // b))]
                    net = nets[bisect.bisect_right(cum, rng.random() * total)]
                    if net:
                        pts = max(0, pts + b * net)
                        nxt = rule(s, net > 0)
                    # 引き分けは次も同じ額
                if path is not None:
                    path.append(pts)
            finals.append(pts)
            if path is not None:
                paths.append(path)
        # 線は、200人を最後の持ち点の順に並べて、等しい間で20人を選ぶ（たまたま良い人・悪い人に偏らないように）
        paths.sort(key=lambda p: p[-1])
        pick = [paths[int((j + 0.5) * len(paths) / SAMPLE)] for j in range(SAMPLE)]
        net = sum(f - START for f in finals)
        out[key] = {
            "avg": net / PEOPLE,
            "up": sum(f > START for f in finals) / PEOPLE,
            "broke": sum(f <= 0 for f in finals) / PEOPLE,
            "wager": wager / PEOPLE,
            "loss_rate": -net / wager,
            "paths": [[round(v, 1) for v in p] for p in pick],
        }
        print(key, f'avg={out[key]["avg"]:+.1f} up={out[key]["up"]:.0%} broke={out[key]["broke"]:.0%} wager={out[key]["wager"]:.0f} loss={out[key]["loss_rate"]:.2%} max={max(max(p) for p in pick)}')
    out["_edge"] = {k: src[k]["edge"] for k in ("basic", "dealer")}
    return out


def chart_svg(paths, top, label):
    """持ち点の動きの線（20人）。点線が始めの100。top は目盛りのいちばん上（全部の決め方で同じにする）。バカラ版と同じ形"""
    W, H = 320, 120
    x = lambda r: r / ROUNDS * W
    y = lambda v: H - min(v, top) / top * H
    lines = "".join(
        '<polyline points="' + " ".join(f"{x(r):.1f},{y(v):.1f}" for r, v in enumerate(p) if r % 2 == 0 or r == ROUNDS) + '"/>'
        for p in paths)
    return (f'<figure class="sim-chart"><div class="sim-plot"><span class="sim-y" style="top:0">{top}</span>'
            f'<span class="sim-y" style="top:{y(START) / H * 100:.1f}%">{START}</span><span class="sim-y" style="top:100%">0</span>'
            f'<svg viewBox="0 0 {W} {H}" preserveAspectRatio="none" role="img" aria-label="{label}">'
            f'<line class="sim-base" x1="0" x2="{W}" y1="{y(START):.1f}" y2="{y(START):.1f}"/>'
            f'<g class="sim-lines">{lines}</g></svg></div></figure>')


if __name__ == "__main__":
    with open(os.path.join(NS, "betting_sim.json"), "w", encoding="utf-8") as f:
        json.dump(simulate(), f, ensure_ascii=False, separators=(",", ":"))
