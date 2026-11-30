"""4言語（ja / en / es / zh-Hant）× 8ページの静的ページを生成する。
使い方: python3 tools/build_pages.py（リポジトリのどこからでも実行可）
本文は tools/ の content_ja_en.json（日本語・英語）、es_content.py、zh_content.py を編集する。
"""
import sys, os, json, html
NS = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(NS)
sys.path.insert(0, NS)
import es_content, zh_content

BASE = "https://happytaro0103.github.io/blackjack-trainer/"
CSS_VER = "8"
ARTICLES = ["blackjack-rules.html", "guide.html", "hard-hands.html", "soft-hands.html", "pairs.html", "house-rules.html"]
PAGES = ARTICLES + ["privacy-policy.html", "contact.html"]
ORDER = ["ja", "en", "es", "zh-Hant"]

LANG = {
  "ja": dict(dir="", locale="ja_JP", name="日本語",
             site="ブラックジャック基本戦略トレーナー", cta="トレーナーで練習する", related="関連する解説",
             foot=dict(trainer="トレーナー", guide="攻略ガイド", privacy="プライバシーポリシー", contact="お問い合わせ"),
             disc="当サイトは学習・娯楽目的の情報サイトです。実際の金銭を賭けるギャンブルを推奨するものではありません。"),
  "en": dict(dir="en/", locale="en_US", name="English",
             site="Blackjack Basic Strategy Trainer", cta="Practice with the trainer", related="Related guides",
             foot=dict(trainer="Trainer", guide="Strategy guide", privacy="Privacy policy", contact="Contact"),
             disc="This site is for learning and entertainment only. It does not encourage gambling with real money."),
  "es": dict(dir="es/", locale="es_ES", name="Español",
             site="Entrenador de estrategia básica de blackjack", cta="Practicar con el entrenador", related="Guías relacionadas",
             foot=dict(trainer="Entrenador", guide="Guía de estrategia", privacy="Política de privacidad", contact="Contacto"),
             disc="Este sitio es solo para aprendizaje y entretenimiento. No fomenta las apuestas con dinero real."),
  "zh-Hant": dict(dir="zh-hant/", locale="zh_TW", name="繁體中文",
             site="21點基本策略訓練器", cta="用訓練器練習", related="相關說明",
             foot=dict(trainer="訓練器", guide="策略指南", privacy="隱私權政策", contact="聯絡我們"),
             disc="本網站僅供學習與娛樂之用，並不鼓勵以真錢賭博。"),
}

# ---- 本文 ----
content = json.load(open(os.path.join(NS, "content_ja_en.json")))
content["es"] = {k: list(v) for k, v in es_content.C.items()}
content["zh-Hant"] = {k: list(v) for k, v in zh_content.C.items()}
for lang in ("ja", "en"):
    # 移転後はお問い合わせ先も blackjack-trainer リポジトリの Issues
    content[lang]["contact.html"][2] = content[lang]["contact.html"][2].replace(
        "happytaro0103/happytaro0103.github.io/issues", "happytaro0103/blackjack-trainer/issues")
for lang in ORDER:
    assert set(content[lang]) == set(PAGES), (lang, set(PAGES) ^ set(content[lang]))

def rel(from_lang, to_lang, fn):
    """from_lang のページから見た to_lang の fn への相対パス"""
    up = "./" if LANG[from_lang]["dir"] == "" else "../"
    return up + LANG[to_lang]["dir"] + fn

def trainer_rel(lang):
    up = "./" if LANG[lang]["dir"] == "" else "../"
    return up if lang == "ja" else up + "?lang=" + lang

PWA_GAP = "<script>/* iPhone のホーム画面アプリでは、表示領域が画面の高さより上の安全領域ぶん短く用意され、画面下に余白が残る。その差の分だけページを下に伸ばす（Safari では何もしない） */(function(){function f(){var r=document.documentElement;var s=navigator.standalone===true||(window.matchMedia&&matchMedia('(display-mode: standalone)').matches);if(!s){r.style.setProperty('--pwa-gap','0px');return;}var full=innerHeight>innerWidth?Math.max(screen.width,screen.height):Math.min(screen.width,screen.height);var g=full-innerHeight;r.style.setProperty('--pwa-gap',(g>0&&g<80?g:0)+'px');}f();addEventListener('resize',f);addEventListener('orientationchange',function(){setTimeout(f,300);});})();</script>"

GLOBE = ('<svg class="globe" viewBox="0 0 24 24" width="16" height="16" aria-hidden="true">'
         '<circle cx="12" cy="12" r="10" fill="none" stroke="currentColor" stroke-width="1.8"/>'
         '<path d="M2 12h20M12 2c2.8 2.9 4.2 6.2 4.2 10S14.8 19.1 12 22M12 2C9.2 4.9 7.8 8.2 7.8 12s1.4 7.1 4.2 10" '
         'fill="none" stroke="currentColor" stroke-width="1.8"/></svg>')

def page(lang, fn):
    L = LANG[lang]
    title, desc, body = content[lang][fn]
    full_title = f"{title} | {L['site']}"
    url = BASE + L["dir"] + fn
    up = "./" if L["dir"] == "" else "../"
    alts = "\n".join(f'<link rel="alternate" hreflang="{l}" href="{BASE + LANG[l]["dir"] + fn}">' for l in ORDER)
    alts += f'\n<link rel="alternate" hreflang="x-default" href="{BASE + fn}">'
    relmap = json.dumps({l: rel(lang, l, fn) for l in ORDER})
    # 保存済みの言語 → なければ端末の言語（ja / es / zh → zh-Hant / その他 en）。検索ロボットは移動させない
    redirect = ("<script>(function(){try{var M=" + relmap + ",P='" + lang + "';"
                "var w=localStorage.getItem('bjLang');"
                "if(!M[w]){if(/bot|crawl|spider|slurp|mediapartners|google-inspectiontool|lighthouse/i.test(navigator.userAgent))return;"
                "var n=((navigator.languages&&navigator.languages[0])||navigator.language||'').toLowerCase();"
                "w=n.indexOf('ja')===0?'ja':n.indexOf('es')===0?'es':n.indexOf('zh')===0?'zh-Hant':'en';}"
                "if(w!==P)location.replace(M[w]);}catch(e){}})();</script>")
    links = [f'<a href="{trainer_rel(lang)}">{L["foot"]["trainer"]}</a>']
    if fn != "guide.html": links.append(f'<a href="./guide.html">{L["foot"]["guide"]}</a>')
    if fn != "privacy-policy.html": links.append(f'<a href="./privacy-policy.html">{L["foot"]["privacy"]}</a>')
    if fn != "contact.html": links.append(f'<a href="./contact.html">{L["foot"]["contact"]}</a>')
    options = "".join(
        f'<option value="{l}" lang="{l}" data-href="{rel(lang, l, fn)}"{" selected" if l == lang else ""}>{LANG[l]["name"]}</option>'
        for l in ORDER)
    related = ""
    if fn in ARTICLES:
        items = "".join(f'<li><a href="./{f}">{content[lang][f][0]}</a></li>' for f in ARTICLES if f != fn)
        related = f'\n<nav class="related">\n  <h2>{L["related"]}</h2>\n  <ul>{items}</ul>\n</nav>'
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<title>{full_title}</title>
<meta name="description" content="{html.escape(desc, quote=True)}">
<link rel="canonical" href="{url}">
{alts}
<meta property="og:type" content="article">
<meta property="og:site_name" content="{L['site']}">
<meta property="og:locale" content="{L['locale']}">
<meta property="og:title" content="{full_title}">
<meta property="og:description" content="{html.escape(desc, quote=True)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}icon-512.jpeg">
<meta name="twitter:card" content="summary">
<link rel="icon" href="{up}icon-192.jpeg">
<link rel="stylesheet" href="{up}guide.css?v={CSS_VER}">
{redirect}
{PWA_GAP}
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-8958269603705149" crossorigin="anonymous"></script>
</head>
<body>
<div class="page-content">
<header class="site">
  <a href="{trainer_rel(lang)}">{L['site']}</a>
  <a class="cta" href="{trainer_rel(lang)}">{L['cta']}</a>
</header>
<main>
<article>
<h1>{title}</h1>
{body.strip()}
</article>{related}
</main>
<p class="disclaimer">{L['disc']}</p>
</div>
<footer>
  <p class="footer-links">{"".join(links)}</p>
  <label class="lang-picker" title="Language">{GLOBE}<select aria-label="Language / 言語" onchange="try{{localStorage.setItem('bjLang',this.value)}}catch(e){{}}location.href=this.options[this.selectedIndex].dataset.href">{options}</select></label>
</footer>
</body>
</html>
'''

for lang in ORDER:
    d = os.path.join(REPO, LANG[lang]["dir"])
    os.makedirs(d, exist_ok=True)
    for fn in PAGES:
        open(os.path.join(d, fn), "w").write(page(lang, fn))

# ---- sitemap ----
sm = ['<?xml version="1.0" encoding="UTF-8"?>',
      '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
def trainer_url(l): return BASE + ("" if l == "ja" else "?lang=" + l)
groups = [[trainer_url(l) for l in ORDER]] + [[BASE + LANG[l]["dir"] + fn for l in ORDER] for fn in PAGES]
for g in groups:
    alt = "".join(f'\n    <xhtml:link rel="alternate" hreflang="{l}" href="{u.replace("&", "&amp;")}"/>' for l, u in zip(ORDER, g))
    for u in g:
        sm.append(f"  <url>\n    <loc>{u.replace('&', '&amp;')}</loc>\n    <lastmod>2026-11-29</lastmod>{alt}\n  </url>")
sm.append("</urlset>\n")
open(os.path.join(REPO, "sitemap.xml"), "w").write("\n".join(sm))
print("generated", len(ORDER) * len(PAGES), "pages,", len(groups) * len(ORDER), "sitemap urls")
