"""基本戦略表のページ（strategy-chart.html）の本文を作る。

表は一般的なルール（複数デッキ・S17・DAS あり・サレンダーなし・ダブルダウン制限なし）での基本戦略。
判断はトレーナー（index.html）の判定と同じになるよう、テストで照合している。
"""
from t2s import to_hans

DEALER = [2, 3, 4, 5, 6, 7, 8, 9, 10, "A"]

def _in(v, lo, hi):
    return v != "A" and lo <= v <= hi

def hard(total, d):
    if total <= 8: return "H"
    if total == 9: return "D" if _in(d, 3, 6) else "H"
    if total == 10: return "D" if _in(d, 2, 9) else "H"
    if total == 11: return "H" if d == "A" else "D"
    if total == 12: return "S" if _in(d, 4, 6) else "H"
    if total <= 16: return "S" if _in(d, 2, 6) else "H"
    return "S"

def soft(total, d):
    if total in (13, 14): return "D" if _in(d, 5, 6) else "H"
    if total in (15, 16): return "D" if _in(d, 4, 6) else "H"
    if total == 17: return "D" if _in(d, 3, 6) else "H"
    if total == 18:
        if _in(d, 3, 6): return "D"
        if d in (2, 7, 8): return "S"
        return "H"
    return "S"

def pair(rank, d):
    if rank in ("A", 8): return "P"
    if rank == 10: return "S"
    if rank == 9: return "S" if d in (7, 10, "A") else "P"
    if rank == 7: return "P" if _in(d, 2, 7) else "H"
    if rank == 6: return "P" if _in(d, 2, 6) else "H"
    if rank == 5: return hard(10, d)
    if rank == 4: return "P" if d in (5, 6) else "H"
    return "P" if _in(d, 2, 7) else "H"   # 2-2, 3-3

CLS = {"H": "act-hit", "S": "act-stand", "D": "act-double", "P": "act-split", "R": "act-surrender"}

# 言語ごとの文言（zh-Hans は zh-Hant から変換）
T = {
 "ja": dict(
   title="ブラックジャック基本戦略表（ハード・ソフト・ペア）",
   desc="ブラックジャックの基本戦略表を1ページにまとめました。ハードハンド・ソフトハンド・ペアの表と、H17やサレンダーで変わる判断の一覧。トレーナーで覚えるまで練習できます。",
   badge="基本戦略表",
   intro="自分の手（左の列）とディーラーの見せ札（上の行）が交わるマスが、正しいアクションです。表は一般的なルール（複数デッキ・ディーラーはソフト17でスタンド〔S17〕・スプリット後のダブルダウンあり〔DAS〕・サレンダーなし）での基本戦略です。",
   legend=dict(H="ヒット", S="スタンド", D="ダブルダウン（できないときはヒット）", P="スプリット"),
   you="自分の手", dealer="ディーラーの見せ札",
   hard="ハードハンド", soft="ソフトハンド", pairs="ペア",
   le8="8以下", ge17="17以上", softrow="A+{x}", pairrow="{r}・{r}",
   ds_note="ソフト18（A+7）でダブルダウンできない（3枚以上の手など）ときはスタンドします。",
   vary="ルールで変わるマス",
   vary_intro="ハウスルールが違うと、次のマスが変わります。",
   vary_items=["H17（ディーラーがソフト17でヒット）: ハード11 vs A はダブルダウン、ソフト18 vs 2 はダブルダウン、ソフト19 vs 6 はダブルダウン",
               "サレンダーあり: ハード16 vs 9・10・A、ハード15 vs 10 はサレンダー（H17ならハード15 vs A・ハード17 vs A・8・8 vs A も）",
               "DASなし: 2・2と3・3は4〜7、4・4はスプリットしない、6・6は3〜6でスプリット",
               "ダブルダウンは9・10・11のみ: ソフトのダブルダウンはヒット（ソフト18・19はスタンド）"],
   trainer="トレーナーの戦略表では、ハウスルールを切り替えて、マスごとの理由も確認できます。",
   trainer_link="トレーナーで戦略表を見る →",
   practice="表を眺めるだけより、問題を解いて覚えるのが近道です。",
   practice_link="トレーナーで練習する →",
   guide="判断の理由は、攻略ガイドの各記事で解説しています。",
   guide_links=["ハードハンドの基本戦略", "ソフトハンドの基本戦略", "ペアの基本戦略", "ハウスルールで変わる基本戦略"],
 ),
 "en": dict(
   title="Blackjack Basic Strategy Chart (Hard, Soft and Pairs)",
   desc="A complete blackjack basic strategy chart on one page: hard hands, soft hands and pairs, plus the plays that change with H17 and surrender. Practice it in the trainer until it sticks.",
   badge="Strategy chart",
   intro="Find your hand in the left column and the dealer's upcard in the top row; the cell where they meet is the right play. This chart is basic strategy for a common rule set: multiple decks, dealer stands on soft 17 (S17), double after split allowed (DAS), no surrender.",
   legend=dict(H="Hit", S="Stand", D="Double down (hit if not allowed)", P="Split"),
   you="Your hand", dealer="Dealer's upcard",
   hard="Hard hands", soft="Soft hands", pairs="Pairs",
   le8="8 or less", ge17="17+", softrow="A+{x}", pairrow="{r}-{r}",
   ds_note="With soft 18 (A+7), stand when you cannot double (for example, with three or more cards).",
   vary="Cells that change with the rules",
   vary_intro="With different house rules, these cells change:",
   vary_items=["H17 (dealer hits soft 17): double hard 11 vs A, soft 18 vs 2 and soft 19 vs 6",
               "Surrender allowed: surrender hard 16 vs 9, 10, A and hard 15 vs 10 (under H17 also hard 15 vs A, hard 17 vs A and 8-8 vs A)",
               "No DAS: split 2-2 and 3-3 vs 4–7, never split 4-4, split 6-6 vs 3–6",
               "Double on 9, 10, 11 only: soft doubles become hits (stand on soft 18 and 19)"],
   trainer="The trainer's strategy chart lets you switch house rules and see the reason for every cell.",
   trainer_link="Open the chart in the trainer →",
   practice="Answering questions is faster than staring at the chart.",
   practice_link="Practice with the trainer →",
   guide="The reasons behind each play are explained in the strategy guide.",
   guide_links=["Basic strategy for hard hands", "Basic strategy for soft hands", "Basic strategy for pairs", "How house rules change basic strategy"],
 ),
 "es": dict(
   title="Tabla de estrategia básica del blackjack (duras, blandas y parejas)",
   desc="La tabla completa de estrategia básica del blackjack en una página: manos duras, blandas y parejas, y las jugadas que cambian con H17 y la rendición. Practícala en el entrenador hasta memorizarla.",
   badge="Tabla de estrategia",
   intro="Busca tu mano en la columna de la izquierda y la carta visible del crupier en la fila de arriba; la casilla donde se cruzan es la jugada correcta. La tabla es la estrategia básica para unas reglas habituales: varias barajas, el crupier se planta con 17 blando (S17), se puede doblar tras separar (DAS) y sin rendición.",
   legend=dict(H="Pedir", S="Plantarse", D="Doblar (si no se puede, pedir)", P="Separar"),
   you="Tu mano", dealer="Carta visible del crupier",
   hard="Manos duras", soft="Manos blandas", pairs="Parejas",
   le8="8 o menos", ge17="17 o más", softrow="A+{x}", pairrow="{r}-{r}",
   ds_note="Con 18 blando (A+7), plántate cuando no puedas doblar (por ejemplo, con tres cartas o más).",
   vary="Casillas que cambian con las reglas",
   vary_intro="Con otras reglas de la casa, cambian estas casillas:",
   vary_items=["H17 (el crupier pide con 17 blando): dobla 11 duro contra A, 18 blando contra 2 y 19 blando contra 6",
               "Con rendición: ríndete con 16 duro contra 9, 10, A y con 15 duro contra 10 (con H17 también 15 duro contra A, 17 duro contra A y 8-8 contra A)",
               "Sin DAS: separa 2-2 y 3-3 contra 4–7, nunca separes 4-4, separa 6-6 contra 3–6",
               "Doblar solo con 9, 10 y 11: los dobles blandos pasan a pedir (plántate con 18 y 19 blandos)"],
   trainer="En la tabla del entrenador puedes cambiar las reglas de la casa y ver el motivo de cada casilla.",
   trainer_link="Ver la tabla en el entrenador →",
   practice="Responder preguntas es más rápido que mirar la tabla.",
   practice_link="Practicar con el entrenador →",
   guide="El motivo de cada jugada se explica en la guía de estrategia.",
   guide_links=["Estrategia básica para manos duras", "Estrategia básica para manos blandas", "Estrategia básica para parejas", "Cómo cambian las reglas de la casa la estrategia básica"],
 ),
 "zh-Hant": dict(
   title="21點基本策略表（硬牌・軟牌・對子）",
   desc="把21點基本策略表整理在一頁：硬牌、軟牌、對子的策略表，以及H17與投降規則下會改變的判斷。可以用訓練器練習到記住為止。",
   badge="基本策略表",
   intro="左欄的手牌與上方莊家明牌交會的格子，就是正確的動作。本表是一般規則（多副牌、莊家軟17停牌〔S17〕、可分牌後加倍〔DAS〕、不可投降）下的基本策略。",
   legend=dict(H="要牌", S="停牌", D="加倍（不能加倍時要牌）", P="分牌"),
   you="你的手牌", dealer="莊家明牌",
   hard="硬牌", soft="軟牌", pairs="對子",
   le8="8以下", ge17="17以上", softrow="A+{x}", pairrow="{r}-{r}",
   ds_note="軟18（A+7）不能加倍時（例如三張以上的手牌）就停牌。",
   vary="會隨規則改變的格子",
   vary_intro="賭場規則不同時，以下格子會改變：",
   vary_items=["H17（莊家軟17要牌）：硬11對A、軟18對2、軟19對6都加倍",
               "可投降：硬16對9、10、A與硬15對10投降（H17時硬15對A、硬17對A、8-8對A也投降）",
               "不可DAS：2-2與3-3對4–7分牌，4-4不分牌，6-6對3–6分牌",
               "只有9、10、11可加倍：軟牌的加倍改為要牌（軟18、19停牌）"],
   trainer="在訓練器的策略表中，可以切換賭場規則，並查看每一格的理由。",
   trainer_link="在訓練器查看策略表 →",
   practice="比起一直看表，做題目更快記住。",
   practice_link="用訓練器練習 →",
   guide="每個判斷的理由，在策略指南的各篇文章中解說。",
   guide_links=["硬牌的基本策略", "軟牌的基本策略", "對子的基本策略", "賭場規則如何改變基本策略"],
 ),
 "ko": dict(
   title="블랙잭 기본 전략표 (하드·소프트·페어)",
   desc="블랙잭 기본 전략표를 한 페이지에 정리했습니다. 하드 핸드·소프트 핸드·페어의 표와 H17·서렌더에 따라 바뀌는 판단 목록. 트레이너로 외울 때까지 연습할 수 있습니다.",
   badge="기본 전략표",
   intro="왼쪽 열의 내 손패와 위쪽 행의 딜러 업카드가 만나는 칸이 올바른 행동입니다. 이 표는 일반적인 규칙(여러 덱, 딜러는 소프트 17에서 스탠드〔S17〕, 스플릿 후 더블 가능〔DAS〕, 서렌더 없음)에서의 기본 전략입니다.",
   legend=dict(H="히트", S="스탠드", D="더블다운 (할 수 없으면 히트)", P="스플릿"),
   you="내 손패", dealer="딜러의 업카드",
   hard="하드 핸드", soft="소프트 핸드", pairs="페어",
   le8="8 이하", ge17="17 이상", softrow="A+{x}", pairrow="{r}-{r}",
   ds_note="소프트 18(A+7)에서 더블다운할 수 없을 때(세 장 이상의 손패 등)는 스탠드합니다.",
   vary="규칙에 따라 바뀌는 칸",
   vary_intro="하우스 룰이 다르면 다음 칸이 바뀝니다.",
   vary_items=["H17(딜러가 소프트 17에서 히트): 하드 11 대 A, 소프트 18 대 2, 소프트 19 대 6은 더블다운",
               "서렌더 가능: 하드 16 대 9·10·A, 하드 15 대 10은 서렌더(H17이면 하드 15 대 A, 하드 17 대 A, 8-8 대 A도)",
               "DAS 불가: 2-2와 3-3은 4~7, 4-4는 스플릿하지 않음, 6-6은 3~6에서 스플릿",
               "더블다운은 9·10·11만: 소프트의 더블다운은 히트(소프트 18·19는 스탠드)"],
   trainer="트레이너의 전략표에서는 하우스 룰을 바꾸고 칸마다 이유도 확인할 수 있습니다.",
   trainer_link="트레이너에서 전략표 보기 →",
   practice="표를 보기만 하는 것보다 문제를 풀며 외우는 것이 빠릅니다.",
   practice_link="트레이너로 연습하기 →",
   guide="판단의 이유는 공략 가이드의 각 글에서 설명합니다.",
   guide_links=["하드 핸드의 기본 전략", "소프트 핸드의 기본 전략", "페어의 기본 전략", "하우스 룰에 따라 달라지는 기본 전략"],
 ),
}

def _hans(v):
    if isinstance(v, str): return to_hans(v)
    if isinstance(v, dict): return {k: _hans(x) for k, x in v.items()}
    if isinstance(v, list): return [_hans(x) for x in v]
    return v
T["zh-Hans"] = _hans(T["zh-Hant"])

def _table(caption, rows, t):
    head = "".join(f"<th scope=\"col\">{d}</th>" for d in DEALER)
    body = ""
    for label, fn in rows:
        cells = "".join(f'<td class="{CLS[a]}">{a}</td>' for a in (fn(d) for d in DEALER))
        body += f'<tr><th scope="row">{label}</th>{cells}</tr>'
    return (f'<div class="table-wrap bs-wrap"><table class="bs-chart"><caption>{caption}</caption>'
            f'<thead><tr><th scope="col" class="bs-corner"><span class="bs-sr">{t["you"]} / {t["dealer"]}</span></th>{head}</tr></thead>'
            f'<tbody>{body}</tbody></table></div>')

def body(lang, trainer_href):
    t = T[lang]
    hard_rows = [(t["le8"], lambda d: hard(8, d))] + [(str(v), (lambda v: lambda d: hard(v, d))(v)) for v in range(9, 17)] + [(t["ge17"], lambda d: hard(17, d))]
    soft_rows = [(t["softrow"].format(t=11 + x, x=x), (lambda x: lambda d: soft(11 + x, d))(x)) for x in range(2, 10)]
    pair_ranks = ["A", 10, 9, 8, 7, 6, 5, 4, 3, 2]
    pair_rows = [(t["pairrow"].format(r=r), (lambda r: lambda d: pair(r, d))(r)) for r in pair_ranks]
    legend = "".join(f'<li><span class="bs-sw {CLS[k]}">{k}</span>{v}</li>' for k, v in t["legend"].items())
    files = ["hard-hands.html", "soft-hands.html", "pairs.html", "house-rules.html"]
    glinks = "".join(f'<li><a href="./{f}">{n}</a></li>' for f, n in zip(files, t["guide_links"]))
    vary = "".join(f"<li>{x}</li>" for x in t["vary_items"])
    return f"""
<p class="lead">{t["intro"]}</p>
<ul class="bs-legend">{legend}</ul>

<h2>{t["hard"]}</h2>
{_table(t["hard"], hard_rows, t)}

<h2>{t["soft"]}</h2>
{_table(t["soft"], soft_rows, t)}
<p class="bs-note">{t["ds_note"]}</p>

<h2>{t["pairs"]}</h2>
{_table(t["pairs"], pair_rows, t)}

<h2>{t["vary"]}</h2>
<p>{t["vary_intro"]}</p>
<ul>{vary}</ul>
<p>{t["trainer"]}</p>
<p class="chart-link"><a href="{trainer_href}#chart">{t["trainer_link"]}</a></p>

<div class="note">{t["practice"]} <a href="{trainer_href}">{t["practice_link"]}</a></div>
<p>{t["guide"]}</p>
<ul>{glinks}</ul>
"""
