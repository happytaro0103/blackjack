"""6言語（ja / en / zh-Hans / zh-Hant / ko / es）× 14ページの静的ページを生成する。
使い方: python3 tools/build_pages.py（リポジトリのどこからでも実行可）
本文は tools/ の content_ja_en.json（日本語・英語）、es_content.py、zh_content.py（繁体字）、ko_content.py を編集する。
「さらに学ぶ」の記事（カウンティング入門・用語集・よくある間違い）は extra_content.py に6言語分まとめてある。
簡体字中国語（zh-Hans）は、繁体字中国語の文章を t2s.py で変換して作る。
"""
import sys, os, json, html, datetime, re
NS = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(NS)
sys.path.insert(0, NS)
import es_content, zh_content, ko_content, chart_page, extra_content
from t2s import to_hans

BASE = "https://happytaro0103.github.io/blackjack/"
CSS_VER = "48"
# アイコンの画像の版（ロゴを差し替えたら上げる。同じ名前の画像を Safari が覚えたまま使うのを防ぐ）
ICON_VER = "5"
# トレーナーの歯車アイコン（index.html の .gear-ico と同じ形）
GEAR_SVG = '<svg class="gear-inline" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 0 1 0 2.83 2 2 0 0 1-2.83 0l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 0 1-2 2 2 2 0 0 1-2-2v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 0 1-2.83 0 2 2 0 0 1 0-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 0 1-2-2 2 2 0 0 1 2-2h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 0 1 0-2.83 2 2 0 0 1 2.83 0l.06.06a1.65 1.65 0 0 0 1.82.33H9a1.65 1.65 0 0 0 1-1.51V3a2 2 0 0 1 2-2 2 2 0 0 1 2 2v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 0 1 2.83 0 2 2 0 0 1 0 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82V9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 0 1 2 2 2 2 0 0 1-2 2h-.09a1.65 1.65 0 0 0-1.51 1z"/></svg>'
ARTICLES = ["blackjack-rules.html", "guide.html", "hard-hands.html", "soft-hands.html", "pairs.html", "house-rules.html"]
HUB = "strategy-guide.html"   # 攻略ガイドの目次ページ（メニュー・フッターの「攻略ガイド」の行き先）
HOWTO = "how-to-use.html"   # トレーナーの使い方（メニューの「使い方」の行き先）
TODAY = datetime.date.today().isoformat()   # サイトマップ・構造化データの更新日は生成した日
CHART = "strategy-chart.html"   # 基本戦略表（ハード・ソフト・ペアの表を1ページに）
# 6記事の続きとして読む「さらに学ぶ」の記事（攻略ガイドの目次ページの下側に並べる）。公開日は記事ごとに持つ
EXTRA = ["card-counting.html", "glossary.html", "myths.html", "betting-systems.html"]
PUBLISHED = {f: "2026-12-01" for f in EXTRA}
PUBLISHED["betting-systems.html"] = "2026-12-05"
# 攻略ガイドの記事の左上のボタンの文字（目次へ戻る）
# ヘッダーの「ゲーム学習トレーナー / ブラックジャック」（親ページの名前と、このアプリの短い名前）
PARENT = {l: ("ゲーム学習トレーナー" if l == "ja" else "Game Learning Trainer") for l in ("ja", "en", "es", "zh-Hant", "zh-Hans", "ko")}
APP = {"ja": "ブラックジャック", "en": "Blackjack", "es": "Blackjack", "zh-Hant": "21點", "zh-Hans": "21点", "ko": "블랙잭"}
TOC_LABEL = {"ja": "目次", "en": "Contents", "es": "Índice", "zh-Hant": "目錄", "zh-Hans": "目录", "ko": "목차"}
PAGES = ARTICLES + [HUB, CHART] + EXTRA + [HOWTO]
# プライバシーポリシー・お問い合わせは、親ページ（ゲーム学習トレーナー）の全アプリ共通のページを使う（このリポジトリには置かない）
SITE = "https://happytaro0103.github.io/"
ORDER = ["ja", "en", "zh-Hans", "zh-Hant", "ko", "es"]   # 言語の選択肢の並び順

LANG = {
  "ja": dict(dir="", locale="ja_JP", name="日本語", notice=dict(text="あなたの設定（{rules}）では、この記事の表と判断が異なるマスがあります。", link="トレーナーの基本戦略表で確認する", sep="・", h17="H17", ls="サレンダーあり", dr="ダブルダウンは9・10・11のみ", nodas="DASなし", h17ls="H17かつサレンダーあり"), menu="メニュー", tsSmall="文字を小さく", tsLarge="文字を大きく", tsGroup="文字の大きさ", howto="使い方", toguide="基本戦略を学ぶなら攻略ガイドへ", short="ブラックジャック",
 cta="トレーナーで練習する", series="攻略ガイド（全6記事）", index="攻略ガイドの目次", next="次に読む", chart="現在のハウスルールの基本戦略表をトレーナーで見る", finish="全6記事を読み終えました。トレーナーで練習しましょう",
             foot=dict(trainer="トレーナー", guide="攻略ガイド", privacy="規約・プライバシー", contact="お問い合わせ"),
             disc="当サイトは学習・娯楽目的の情報サイトです。実際の金銭を賭けるギャンブルを推奨するものではありません。基本戦略は勝利を保証するものではなく、当サイトの情報を利用した結果について一切の責任を負いません。"),
  "en": dict(dir="en/", locale="en_US", name="English", notice=dict(text="With your settings ({rules}), some decisions differ from the tables in this article.", link="Check the strategy chart in the trainer", sep=", ", h17="H17", ls="surrender", dr="double on 9-11 only", nodas="no DAS", h17ls="H17 with surrender"), menu="Menu", tsSmall="Smaller text", tsLarge="Larger text", tsGroup="Text size", howto="How to use", toguide="Learn basic strategy in the Strategy Guide", short="Blackjack",
 cta="Practice with the trainer", series="Strategy guide (6 articles)", index="Guide contents", next="Read next", chart="See the chart for your house rules in the trainer", finish="You\'ve finished all 6 articles. Practice with the trainer",
             foot=dict(trainer="Trainer", guide="Strategy guide", privacy="Terms & Privacy", contact="Contact"),
             disc="This site is for learning and entertainment only. It does not encourage gambling with real money. Basic strategy does not guarantee winning, and we accept no responsibility for any results of using the information on this site."),
  "es": dict(dir="es/", locale="es_ES", name="Español", notice=dict(text="Con tu configuración ({rules}), algunas decisiones son distintas de las tablas de este artículo.", link="Ver la tabla de estrategia en el entrenador", sep=", ", h17="H17", ls="con rendición", dr="doblar solo con 9-11", nodas="sin DAS", h17ls="H17 con rendición"), menu="Menú", tsSmall="Texto más pequeño", tsLarge="Texto más grande", tsGroup="Tamaño del texto", howto="Cómo usar", toguide="Aprende la estrategia básica en la guía", short="Blackjack",
 cta="Practicar con el entrenador", series="Guía de estrategia (6 artículos)", index="Índice de la guía", next="Siguiente lectura", chart="Ver la tabla con tus reglas en el entrenador", finish="Has terminado los 6 artículos. Practica con el entrenador",
             foot=dict(trainer="Entrenador", guide="Guía de estrategia", privacy="Términos y privacidad", contact="Contacto"),
             disc="Este sitio es solo para aprendizaje y entretenimiento. No fomenta las apuestas con dinero real. La estrategia básica no garantiza ganar y no nos hacemos responsables de ningún resultado derivado del uso de la información de este sitio."),
  "zh-Hant": dict(dir="zh-hant/", locale="zh_TW", name="繁體中文", notice=dict(text="在你的設定（{rules}）下，有些判斷與本文的表格不同。", link="在訓練器查看基本策略表", sep="、", h17="H17", ls="可投降", dr="僅9-11可加倍", nodas="不可DAS", h17ls="H17且可投降"), menu="選單", tsSmall="縮小文字", tsLarge="放大文字", tsGroup="文字大小", howto="使用方法", toguide="想學習基本策略，請看策略指南", short="21點",
 cta="用訓練器練習", series="策略指南（共6篇）", index="指南目錄", next="下一篇", chart="在訓練器查看符合目前規則的基本策略表", finish="6篇全部讀完了，用訓練器練習吧",
             foot=dict(trainer="訓練器", guide="策略指南", privacy="條款與隱私", contact="聯絡我們"),
             disc="本網站僅供學習與娛樂之用，並不鼓勵以真錢賭博。基本策略並不保證獲勝，對於使用本網站資訊所產生的任何結果，本網站概不負責。"),
  "ko": dict(dir="ko/", locale="ko_KR", name="한국어", notice=dict(text="현재 설정({rules})에서는 이 글의 표와 판단이 다른 칸이 있습니다.", link="트레이너의 기본 전략표에서 확인하기", sep=", ", h17="H17", ls="서렌더 가능", dr="더블다운은 9·10·11만", nodas="DAS 불가", h17ls="H17이고 서렌더 가능"), menu="메뉴", tsSmall="글자 작게", tsLarge="글자 크게", tsGroup="글자 크기", howto="사용 방법", toguide="기본 전략을 배우려면 공략 가이드로", short="블랙잭",
 cta="트레이너로 연습하기", series="공략 가이드 (전 6편)", index="공략 가이드 목차", next="다음에 읽기", chart="현재 하우스 룰의 기본 전략표를 트레이너에서 보기", finish="6편을 모두 읽었습니다. 트레이너로 연습해 보세요",
             foot=dict(trainer="트레이너", guide="공략 가이드", privacy="약관·개인정보", contact="문의"),
             disc="이 사이트는 학습·오락 목적의 정보 사이트입니다. 실제 돈을 거는 도박을 권장하지 않습니다. 기본 전략은 승리를 보장하지 않으며, 이 사이트의 정보를 이용한 결과에 대해 일절 책임지지 않습니다."),
}

# ---- 本文 ----
content = json.load(open(os.path.join(NS, "content_ja_en.json")))
content["es"] = {k: list(v) for k, v in es_content.C.items()}
content["zh-Hant"] = {k: list(v) for k, v in zh_content.C.items()}
content["ko"] = {k: list(v) for k, v in ko_content.C.items()}
for _l, _pages in extra_content.E.items():
    for _f, _v in _pages.items():
        content[_l][_f] = list(_v)

# ---- 記事「賭ける額の決め方を比べる」の数字・グラフ・表（tools/betting_sim.json から差し込む。計算は betting_sim.py） ----
import betting_sim  # noqa: E402
SIM = json.load(open(os.path.join(NS, "betting_sim.json"), encoding="utf-8"))


def fill_sim(text, lang):
    """{{sim.chart.x}}（持ち点の線）、{{sim.table}}（6つのまとめ）、{{sim.table2}}（打ち方の比べ）、
    {{sim.loss.x}}（減り）、{{sim.edge.basic|dealer}}（ハウスエッジ）、{{sim.lossmin}}・{{sim.lossmax}}（6つの減りの幅）を差し込む"""
    if "{{sim." not in text:
        return text
    T = extra_content.SIM[lang]
    six = ["flat", "martingale", "parlay", "dalembert", "cocomo", "1326"]
    top = int(max(100, -(-max(max(max(p) for p in SIM[k]["paths"]) for k in six + ["flat_dealer"]) // 100) * 100))
    text = re.sub(r"\{\{sim\.chart\.([a-z0-9_]+)\}\}", lambda m: betting_sim.chart_svg(SIM[m.group(1)]["paths"], top, T["names"][m.group(1)]), text)
    sg = lambda v: ("+" if v > 0 else "−" if v < 0 else "±") + f"{abs(v):.1f}"
    pc = lambda v: f"{v * 100:.1f}"
    head = "".join(f"<th>{h}</th>" for h in T["head"])
    table = lambda keys: (f'<div class="table-wrap"><table class="sim-table"><tr>{head}</tr>' + "".join(
        f'<tr><td>{T["names"][k]}</td><td>{sg(SIM[k]["avg"])}</td><td>{SIM[k]["up"]:.0%}</td><td>{SIM[k]["broke"]:.0%}</td><td>{SIM[k]["wager"]:.0f}</td><td>{SIM[k]["loss_rate"]:.1%}</td></tr>'
        for k in keys) + "</table></div>")
    text = text.replace("{{sim.table}}", table(six)).replace("{{sim.table2}}", table(["flat", "flat_dealer"]))
    loss = [SIM[k]["loss_rate"] for k in six]
    text = text.replace("{{sim.lossmin}}", pc(min(loss))).replace("{{sim.lossmax}}", pc(max(loss)))
    text = re.sub(r"\{\{sim\.loss\.([a-z0-9_]+)\}\}", lambda m: pc(SIM[m.group(1)]["loss_rate"]), text)
    text = re.sub(r"\{\{sim\.edge\.([a-z]+)\}\}", lambda m: f'{SIM["_edge"][m.group(1)] * 100:.{1 if m.group(1) == "dealer" else 2}f}', text)
    assert "{{sim." not in text, text[text.index("{{sim."):][:40]
    return text


for _l in content:
    if "betting-systems.html" in content[_l]:
        content[_l]["betting-systems.html"][2] = fill_sim(content[_l]["betting-systems.html"][2], _l)
# ---- 攻略ガイドの目次ページ（本文はここで組み立てる） ----
HUB_TEXT = {
  "ja": dict(title="攻略ガイド",
             desc="ブラックジャックの基本戦略を学ぶための全6記事の目次。基本ルールから、ハード・ソフト・ペアの判断、ハウスルールによる違いまで順番に解説します。",
             intro="基本戦略を、6つの記事で順番に解説しています。初めての方は1から、ルールを知っている方は3から読むのがおすすめです。",
             items=["カードの数え方、勝負の流れ、ヒット・スタンドなどの用語", "基本戦略とは何か、なぜ有効か、効率よく覚えるコツ",
                    "Aを含まない手。合計12〜16の考え方とダブルダウン", "Aを11と数える手。間違えやすいソフト18の判断",
                    "スプリットすべきペアと、しないペア", "S17/H17・DAS・サレンダーで変わる判断"]),
  "en": dict(title="Strategy Guide",
             desc="Table of contents for our 6-article blackjack basic strategy guide: from the rules to hard hands, soft hands, pairs and house rule differences.",
             intro="This guide explains basic strategy step by step in six articles. New players should start at 1; if you already know the rules, start at 3.",
             items=["Card values, how a round works, and terms like hit and stand", "What basic strategy is, why it works, and how to memorize it",
                    "Hands without an Ace: playing 12–16 and when to double", "Hands with an Ace counted as 11, including the tricky soft 18",
                    "Which pairs to split and which to keep", "How S17/H17, DAS and surrender change your plays"]),
  "es": dict(title="Guía de estrategia",
             desc="Índice de la guía de estrategia básica del blackjack en 6 artículos: desde las reglas hasta las manos duras, blandas, parejas y las diferencias por reglas de la casa.",
             intro="Esta guía explica la estrategia básica paso a paso en seis artículos. Si eres principiante, empieza por el 1; si ya conoces las reglas, empieza por el 3.",
             items=["Valor de las cartas, cómo se juega una ronda y términos como pedir y plantarse", "Qué es la estrategia básica, por qué funciona y cómo memorizarla",
                    "Manos sin As: cómo jugar 12–16 y cuándo doblar", "Manos con un As que cuenta como 11, incluido el difícil 18 blando",
                    "Qué parejas separar y cuáles no", "Cómo cambian tus jugadas con S17/H17, DAS y la rendición"]),
  "zh-Hant": dict(title="策略指南",
             desc="21點基本策略指南共6篇的目錄：從基本規則到硬牌、軟牌、對子的判斷，以及賭場規則造成的差異。",
             intro="本指南以6篇文章依序解說基本策略。新手建議從第1篇開始，已經熟悉規則的人可以從第3篇開始。",
             items=["牌的點數、一局的流程，以及要牌、停牌等用語", "什麼是基本策略、為什麼有效、如何記住",
                    "沒有A的手牌：12–16點的判斷與加倍時機", "A算11點的手牌，包括容易出錯的軟18",
                    "哪些對子要分牌、哪些不分", "S17/H17、DAS、投降如何改變判斷"]),
  "ko": dict(title="공략 가이드",
             desc="블랙잭 기본 전략을 배우는 전 6편의 목차: 기본 규칙부터 하드·소프트·페어의 판단, 하우스 룰에 따른 차이까지.",
             intro="이 가이드는 기본 전략을 6편의 글로 차례대로 설명합니다. 처음이라면 1편부터, 규칙을 알고 있다면 3편부터 읽는 것을 추천합니다.",
             items=["카드의 점수, 한 판의 흐름, 히트·스탠드 같은 용어", "기본 전략이란 무엇이며 왜 효과가 있는지, 효율적으로 외우는 요령",
                    "A가 없는 손패: 12~16의 판단과 더블다운하는 때", "A를 11로 세는 손패와 틀리기 쉬운 소프트 18",
                    "스플릿해야 하는 페어와 하지 않는 페어", "S17/H17·DAS·서렌더에 따라 바뀌는 판단"]),
}
def _hans(v):
    if isinstance(v, str): return to_hans(v)
    if isinstance(v, dict): return {k: _hans(x) for k, x in v.items()}
    if isinstance(v, list): return [_hans(x) for x in v]
    return v
LANG["zh-Hans"] = _hans(LANG["zh-Hant"])
LANG["zh-Hans"].update(dir="zh-hans/", locale="zh_CN", name="简体中文")
HUB_TEXT["zh-Hans"] = _hans(HUB_TEXT["zh-Hant"])
# 一覧の見出し・基本戦略表の説明・「今読んでいる記事」
LIST_TEXT = {
  "ja": dict(glance="一覧で見る", order="順番に読む（全6記事）", chart_desc="全パターンの答えを1つの表で確認", now="今読んでいる記事"),
  "en": dict(glance="At a glance", order="Read in order (6 articles)", chart_desc="Every play in one table", now="Reading now"),
  "es": dict(glance="De un vistazo", order="Lee en orden (6 artículos)", chart_desc="Todas las jugadas en una sola tabla", now="Leyendo ahora"),
  "zh-Hant": dict(glance="一覽", order="依序閱讀（共6篇）", chart_desc="用一張表確認所有情況的答案", now="目前閱讀中"),
  "ko": dict(glance="한눈에 보기", order="순서대로 읽기 (전 6편)", chart_desc="모든 경우의 정답을 하나의 표로 확인", now="지금 읽는 글"),
}
LIST_TEXT["zh-Hans"] = _hans(LIST_TEXT["zh-Hant"])
# 基本戦略表の行の印（表の絵）
TABLE_ICON = ('<svg viewBox="0 0 24 24" width="14" height="14" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2">'
              '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 10h18M3 15h18M9 4v16"/></svg>')
HUB_MORE = dict(extra_content.HUB_MORE)
HUB_MORE["zh-Hans"] = _hans(HUB_MORE["zh-Hant"])
content["zh-Hans"] = {k: [to_hans(x).replace("lang=zh-Hant", "lang=zh-Hans") for x in v] for k, v in content["zh-Hant"].items()}
for lang in ORDER:
    h = HUB_TEXT[lang]
    lis = "".join(
        f'<li><a href="./{f}"><span class="gi-num">{i + 1}</span><span class="gi-body">'
        f'<span class="gi-title">{content[lang][f][0]}</span><span class="gi-desc">{h["items"][i]}</span></span></a></li>'
        for i, f in enumerate(ARTICLES))
    ct = chart_page.T[lang]
    m = HUB_MORE[lang]
    more = "".join(
        # 「さらに学ぶ」は順番に読む記事ではないので、番号のかわりに「+」の印を付ける（バカラ版と同じ）
        f'<li><a href="./{f}"><span class="gi-num">+</span><span class="gi-body">'
        f'<span class="gi-title">{content[lang][f][0]}</span><span class="gi-desc">{m["items"][f]}</span></span></a></li>'
        for f in EXTRA)
    t = LIST_TEXT[lang]
    # 枠の中に枠を作らず、区切り線の一覧の行で並べる（一覧で見る → 順番に読む → さらに学ぶ）
    chart_row = (f'<li><a href="./{CHART}"><span class="gi-num">{TABLE_ICON}</span><span class="gi-body">'
                 f'<span class="gi-title">{ct["badge"]}</span><span class="gi-desc">{t["chart_desc"]}</span></span></a></li>')
    content[lang][HUB] = [h["title"], h["desc"], f'<p class="lead">{h["intro"]}</p>'
                          f'\n<h2>{t["glance"]}</h2>\n<ol class="guide-index">{chart_row}</ol>'
                          f'\n<h2>{t["order"]}</h2>\n<ol class="guide-index">{lis}</ol>'
                          f'\n<h2>{m["heading"]}</h2>\n<ol class="guide-index guide-more">{more}</ol>']
    # 基本戦略表のページ
    _up = "./" if LANG[lang]["dir"] == "" else "../"
    content[lang][CHART] = [ct["title"], ct["desc"], chart_page.body(lang, _up if lang == "ja" else _up + "?lang=" + lang)]

for lang in ORDER:
    assert set(content[lang]) == set(PAGES), (lang, set(PAGES) ^ set(content[lang]))

def rel(from_lang, to_lang, fn):
    """from_lang のページから見た to_lang の fn への相対パス"""
    up = "./" if LANG[from_lang]["dir"] == "" else "../"
    return up + LANG[to_lang]["dir"] + fn

def trainer_rel(lang):
    up = "./" if LANG[lang]["dir"] == "" else "../"
    return up if lang == "ja" else up + "?lang=" + lang

GLOBE = ('<svg class="globe" viewBox="0 0 24 24" width="16" height="16" aria-hidden="true">'
         '<circle cx="12" cy="12" r="10" fill="none" stroke="currentColor" stroke-width="1.8"/>'
         '<path d="M2 12h20M12 2c2.8 2.9 4.2 6.2 4.2 10S14.8 19.1 12 22M12 2C9.2 4.9 7.8 8.2 7.8 12s1.4 7.1 4.2 10" '
         'fill="none" stroke="currentColor" stroke-width="1.8"/></svg>')

def page(lang, fn):
    L = LANG[lang]
    title, desc, body = content[lang][fn]
    # 検索結果で記事名が切れないよう、後ろのサイト名は短い名前にし、長くなるときは付けない
    full_title = f"{title} | {L['short']}"
    if len(full_title) > 65:
        full_title = title
    url = BASE + L["dir"] + fn
    up = "./" if L["dir"] == "" else "../"
    alts = "\n".join(f'<link rel="alternate" hreflang="{l}" href="{BASE + LANG[l]["dir"] + fn}">' for l in ORDER)
    alts += f'\n<link rel="alternate" hreflang="x-default" href="{BASE + fn}">'
    relmap = json.dumps({l: rel(lang, l, fn) for l in ORDER})
    # 保存済みの言語 → なければ端末の言語（ja / es / ko / zh は台湾・香港・マカオ・繁体字なら zh-Hant、それ以外は zh-Hans / その他 en）。検索ロボットは移動させない
    redirect = ("<script>(function(){try{var M=" + relmap + ",P='" + lang + "';"
                "var w=localStorage.getItem('bjLang');"
                "if(!M[w]){if(/bot|crawl|spider|slurp|mediapartners|google-inspectiontool|lighthouse/i.test(navigator.userAgent))return;"
                "var n=((navigator.languages&&navigator.languages[0])||navigator.language||'').toLowerCase();"
                "w=n.indexOf('ja')===0?'ja':n.indexOf('es')===0?'es':n.indexOf('ko')===0?'ko':n.indexOf('zh')===0?(/hant|tw|hk|mo/.test(n)?'zh-Hant':'zh-Hans'):'en';}"
                "if(w!==P)location.replace(M[w]);}catch(e){}})();</script>")
    # トレーナーへ戻るのはヘッダーの「メニュー」ボタン。フッターはトレーナーと同じ3つ（表示中のページは除く）
    links = []
    badge = (L["howto"] if fn == HOWTO else chart_page.T[lang]["badge"] if fn == CHART else L["foot"]["guide"])
    # 攻略ガイドの入口はトレーナーのメニューと記事上部の目次にあるため、フッターには置かない
    links.append(f'<a href="{SITE}{L["dir"]}terms.html">{L["foot"]["privacy"]}</a>')
    links.append(f'<a href="{SITE}{L["dir"]}contact.html">{L["foot"]["contact"]}</a>')
    options = "".join(
        f'<option value="{l}" lang="{l}" data-href="{rel(lang, l, fn)}"{" selected" if l == lang else ""}>{LANG[l]["name"]}</option>'
        for l in ORDER)
    series = ""
    after = ""
    # 左上のボタン: 攻略ガイドの記事（6記事・さらに学ぶ・基本戦略表）では、1つ上の「目次」へ戻る
    # （入門のレッスン中に「一覧」へ戻るのと同じ考え方）。目次・使い方などは、トレーナーの「メニュー」へ戻る
    in_guide = fn in ARTICLES or fn in EXTRA or fn == CHART
    # 6記事: 上部に、入門と同じ進み具合のバー（全6本。今読んでいる記事までを塗る）
    prog = ""
    if fn in ARTICLES:
        i_ = ARTICLES.index(fn)
        prog = (f'<div class="tut-prog" role="img" aria-label="{i_ + 1}/{len(ARTICLES)}">'
                + "".join('<i class="d"></i>' if k < i_ else ('<i class="c"></i>' if k == i_ else '<i></i>') for k in range(len(ARTICLES))) + '</div>')
    back_href = f"./{HUB}" if in_guide else trainer_rel(lang)
    back_label = TOC_LABEL[lang] if in_guide else L["menu"]
    if fn == HOWTO:
        # 使い方を読んだ後は、攻略ガイドへ進める（練習に戻るのは上の「メニュー」ボタン）
        after = f'\n<a class="next-card" href="./{HUB}"><span class="next-title">{L["toguide"]}</span></a>'
    if fn in ARTICLES:
        # 記事の上部の現在地は、ヘッダーの進み具合のバーで示す（上の prog）
        idx = ARTICLES.index(fn)
        # 上部の折りたたみの目次はやめ、ヘッダーの進み具合のバーで現在地を示す（目次へは左上の「目次」と記事の最後のリンクから）
        # 記事の最後: 戦略表へのリンク（該当記事のみ）と「次に読む」
        if fn in ("hard-hands.html", "soft-hands.html", "pairs.html", "house-rules.html"):
            after += f'\n<p class="chart-link"><a href="{trainer_rel(lang)}#chart">{L["chart"]}</a></p>'
        if idx + 1 < len(ARTICLES):
            nf = ARTICLES[idx + 1]
            after += (f'\n<a class="next-card" href="./{nf}"><span class="next-label">{L["next"]}</span>'
                      f'<span class="next-title">{content[lang][nf][0]}</span></a>')
        else:
            after += f'\n<a class="next-card" href="{trainer_rel(lang)}"><span class="next-title">{L["finish"]}</span></a>'
    if fn in EXTRA:
        m = HUB_MORE[lang]
        others = "".join(f'<li><a href="./{f}">{content[lang][f][0]}</a></li>' for f in EXTRA if f != fn)
        after += (f'\n<h2>{m["heading"]}</h2>\n<ul class="more-list">{others}</ul>'
                  f'\n<p class="back-link"><a class="series-back" href="./{HUB}">{L["index"]}</a></p>')
    # 記事の最後: どの記事も、最後に「攻略ガイドの目次」へ戻るリンクを置く（さらに学ぶの記事は上で追加済み）
    if fn in ARTICLES or fn == CHART:
        after += f'\n<p class="back-link"><a class="series-back" href="./{HUB}">{L["index"]}</a></p>'
    # 表を載せている記事: 読んでいる人の設定が記事の前提と違うときだけ、表の上に案内を出す
    NOTICE_KIND = {"hard-hands.html": "hard", "soft-hands.html": "soft", "pairs.html": "pair"}
    notice_script = ""
    if fn in NOTICE_KIND:
        N = L["notice"]
        before, sep_, rest_ = N["text"].partition("{rules}")
        box = (f'<div class="rules-notice" data-assume="{NOTICE_KIND[fn]}" hidden><p>{before}<span class="rn-rules"></span>{rest_}</p>'
               f'<a href="{trainer_rel(lang)}#chart">{N["link"]}</a></div>\n')
        i = body.find("<h2>")
        body = body[:i] + box + body[i:] if i >= 0 else box + body
        labels = json.dumps({k: N[k] for k in ("h17", "ls", "dr", "nodas", "h17ls")}, ensure_ascii=False)
        notice_script = ("<script>(function(){try{var s=JSON.parse(localStorage.getItem('bjTrainerState_v1')||'null');"
                         "var r=s&&s.rules,el=document.querySelector('.rules-notice');if(!r||!el)return;var k=el.dataset.assume,d=[];"
                         "if(k==='hard'){if(r.soft17==='H17')d.push('h17');if(r.surrender==='yes')d.push('ls');}"
                         "if(k==='soft'){if(r.soft17==='H17')d.push('h17');if(r.doubleRestriction==='9-11')d.push('dr');}"
                         "if(k==='pair'){if(r.das==='no')d.push('nodas');if(r.soft17==='H17'&&r.surrender==='yes')d.push('h17ls');}"
                         "if(!d.length)return;var T=" + labels + ";"
                         "el.querySelector('.rn-rules').textContent=d.map(function(x){return T[x];}).join(" + json.dumps(N["sep"], ensure_ascii=False) + ");"
                         "el.hidden=false;}catch(e){}})();</script>\n")
    # 構造化データ: ページの位置（トレーナー > 攻略ガイド > 記事）と、記事としての情報
    trainer_abs = BASE + ("" if lang == "ja" else "?lang=" + lang)
    crumbs = [(L["foot"]["trainer"], trainer_abs)]
    if fn != HUB:
        crumbs.append((L["foot"]["guide"], BASE + L["dir"] + HUB))
    crumbs.append((title, url))
    graph = [{"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(crumbs)]}]
    if fn in ARTICLES or fn in EXTRA or fn in (CHART, HOWTO):
        person = {"@type": "Person", "name": "happytaro0103", "url": "https://github.com/happytaro0103"}
        graph.append({"@type": "Article", "headline": title, "description": desc, "inLanguage": lang, "url": url,
                      "mainEntityOfPage": url, "image": BASE + "icon-512.png?v=" + ICON_VER, "datePublished": PUBLISHED.get(fn, "2026-07-11"),
                      "dateModified": TODAY, "author": person, "publisher": person})
    elif fn == HUB:
        graph.append({"@type": "CollectionPage", "name": title, "description": desc, "inLanguage": lang, "url": url})
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("</", "<\\/")
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no, viewport-fit=cover">
<meta name="theme-color" content="#0a3d2e">
<script>/* 保存された文字の大きさを、表示前に反映する */try{{var t=parseFloat(localStorage.getItem('bjTextScale'));if(t>=0.85&&t<=1.8)document.documentElement.style.setProperty('--ts',t);}}catch(e){{}}</script>
<meta name="google-adsense-account" content="ca-pub-8958269603705149">
<title>{full_title}</title>
<meta name="description" content="{html.escape(desc, quote=True)}">
<link rel="canonical" href="{url}">
{alts}
<meta property="og:type" content="article">
<meta property="og:site_name" content="{PARENT[lang]}">
<meta property="og:locale" content="{L['locale']}">
<meta property="og:title" content="{full_title}">
<meta property="og:description" content="{html.escape(desc, quote=True)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}icon-512.png?v={ICON_VER}">
<meta name="twitter:card" content="summary">
<link rel="icon" href="{up}icon-192.png?v={ICON_VER}">
<link rel="stylesheet" href="{up}guide.css?v={CSS_VER}">
<script type="application/ld+json">{ld}</script>
{redirect}
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-8958269603705149" crossorigin="anonymous"></script>
</head>
<body>
<header class="site">
  <div class="site-title"><a class="site-parent" href="{SITE}{LANG[lang]["dir"]}">{PARENT[lang]}</a><span class="sep"> / </span><a class="crumb-app" href="{trainer_rel(lang)}">{APP[lang]}</a><span class="sep"> / </span><span class="crumb-cur">{badge}</span></div>
  <div class="play-header"><a class="back-btn" href="{back_href}">{back_label}</a>{prog}<span class="mode-badge">{badge}</span></div>
</header>
<div class="page-content">
<main>
{series}<article>
<h1>{title}</h1>
{body.strip()}
</article>{after}
</main>
<p class="disclaimer">{L['disc']}</p>
</div>
<footer>
  <p class="footer-links">{"".join(links)}</p>
  <label class="lang-picker" title="Language">{GLOBE}<select aria-label="Language / 言語" onchange="try{{localStorage.setItem('bjLang',this.value)}}catch(e){{}}location.href=this.options[this.selectedIndex].dataset.href">{options}</select></label>
</footer>
{notice_script}<script>
/* 2本指・ダブルタップでの拡大の無効化（文字の大きさはトレーナーの設定画面で変え、ここでは保存された大きさを使う） */
(function(){{
['gesturestart','gesturechange','gestureend'].forEach(function(t){{document.addEventListener(t,function(e){{e.preventDefault();}},{{passive:false}});}});
document.addEventListener('touchmove',function(e){{if(e.touches.length>1)e.preventDefault();}},{{passive:false}});
/* ダブルタップでの拡大の念のための対策: 素早い2回目のタップは普通のタップとして扱う */
var lt=0,st=null;document.addEventListener('touchstart',function(e){{st=e.touches.length===1?{{x:e.touches[0].clientX,y:e.touches[0].clientY}}:null;}},{{passive:true}});
document.addEventListener('touchend',function(e){{var c=e.changedTouches[0];if(!st||!c||Math.abs(c.clientX-st.x)>=10||Math.abs(c.clientY-st.y)>=10)return;var n=Date.now();if(n-lt<350&&!e.target.closest('select,input,textarea')){{e.preventDefault();var t=e.target.closest('button,a,summary,label');if(t)t.click();}}lt=n;}},{{passive:false}});}})();
</script>
<script>
/* 記事の進み具合のバー：今の記事の線は、記事のどこまで見たか（画面の下端の位置）まで塗る（入門のレッスン中と同じ見せ方） */
(function(){{var c=document.querySelector('.tut-prog i.c'),s=document.querySelector('.page-content');if(!c||!s)return;
function u(){{var h=s.scrollHeight,p=h>0?Math.min(1,(s.scrollTop+s.clientHeight)/h):1;c.style.setProperty('--p',Math.round(p*100)+'%');}}
s.addEventListener('scroll',u,{{passive:true}});window.addEventListener('resize',u);u();}})();
</script>
</body>
</html>
'''

for lang in ORDER:
    d = os.path.join(REPO, LANG[lang]["dir"])
    os.makedirs(d, exist_ok=True)
    for fn in PAGES:
        # 本文中の歯車の絵文字「⚙」は、トレーナーの歯車アイコンと同じ線画の SVG に置き換える
        open(os.path.join(d, fn), "w").write(page(lang, fn).replace("\u2699", GEAR_SVG))

# ---- sitemap ----
sm = ['<?xml version="1.0" encoding="UTF-8"?>',
      '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
def trainer_url(l): return BASE + ("" if l == "ja" else "?lang=" + l)
groups = [[trainer_url(l) for l in ORDER]] + [[BASE + LANG[l]["dir"] + fn for l in ORDER] for fn in PAGES]
for g in groups:
    alt = "".join(f'\n    <xhtml:link rel="alternate" hreflang="{l}" href="{u.replace("&", "&amp;")}"/>' for l, u in zip(ORDER, g))
    for u in g:
        sm.append(f"  <url>\n    <loc>{u.replace('&', '&amp;')}</loc>\n    <lastmod>{TODAY}</lastmod>{alt}\n  </url>")
sm.append("</urlset>\n")
open(os.path.join(REPO, "sitemap.xml"), "w").write("\n".join(sm))
print("generated", len(ORDER) * len(PAGES), "pages,", len(groups) * len(ORDER), "sitemap urls")
