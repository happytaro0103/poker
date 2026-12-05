"""攻略ガイドの静的ページを作る（ブラックジャック版の tools/build_pages.py と同じ作り）。
使い方: python3 tools/build_pages.py（リポジトリのどこからでも実行可）。終わったら rm -rf tools/__pycache__
本文は tools/content_ja.py。いまは日本語だけ。公開の前にほかの5言語を翻訳したら、
LANG・ORDER・CONTENT に言語を足す（ページは en/ などのフォルダに作られ、言語の選択と自動の切り替えも出る）。
"""
import sys, os, json, html, datetime
NS = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(NS)
sys.path.insert(0, NS)
import content_ja

BASE = "https://happytaro0103.github.io/poker/"
SITE = "https://happytaro0103.github.io/"
CSS_VER = "3"
ICON_VER = "1"
TODAY = datetime.date.today().isoformat()
PUBLISHED = "2026-12-04"
GEAR_SVG = '<svg class="gear-inline" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 0 1 0 2.83 2 2 0 0 1-2.83 0l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 0 1-2 2 2 2 0 0 1-2-2v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 0 1-2.83 0 2 2 0 0 1 0-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 0 1-2-2 2 2 0 0 1 2-2h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 0 1 0-2.83 2 2 0 0 1 2.83 0l.06.06a1.65 1.65 0 0 0 1.82.33H9a1.65 1.65 0 0 0 1-1.51V3a2 2 0 0 1 2-2 2 2 0 0 1 2 2v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 0 1 2.83 0 2 2 0 0 1 0 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82V9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 0 1 2 2 2 2 0 0 1-2 2h-.09a1.65 1.65 0 0 0-1.51 1z"/></svg>'

ARTICLES = ["poker-rules.html", "hand-rankings.html", "positions.html", "starting-hands.html", "postflop.html"]
EXTRA = ["reading-opponents.html", "mistakes.html", "glossary.html"]
HUB = "strategy-guide.html"
HOWTO = "how-to-use.html"
PAGES = ARTICLES + [HUB] + EXTRA + [HOWTO]

ORDER = ["ja"]
LANG = {
  "ja": dict(dir="", locale="ja_JP", name="日本語", menu="メニュー", toc="目次", howto="使い方", short="ポーカー",
             parent="ゲーム学習トレーナー", app="ポーカー",
             toguide="ポーカーの考え方を学ぶなら攻略ガイドへ", index="攻略ガイドの目次", next="次に読む",
             finish="全5記事を読み終えました。トレーナーで練習しましょう",
             foot=dict(trainer="トレーナー", guide="攻略ガイド", privacy="規約・プライバシー", contact="お問い合わせ"),
             disc="当サイトは学習・娯楽目的の情報サイトです。実際の金銭を賭けるギャンブルを推奨するものではありません。紹介する戦略は勝利を保証するものではなく、当サイトの情報を利用した結果について一切の責任を負いません。"),
}
CONTENT = {"ja": content_ja}

TABLE_ICON = ('<svg viewBox="0 0 24 24" width="14" height="14" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2">'
              '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 10h18M3 15h18M9 4v16"/></svg>')
GLOBE = ('<svg class="globe" viewBox="0 0 24 24" width="16" height="16" aria-hidden="true">'
         '<circle cx="12" cy="12" r="10" fill="none" stroke="currentColor" stroke-width="1.8"/>'
         '<path d="M2 12h20M12 2c2.8 2.9 4.2 6.2 4.2 10S14.8 19.1 12 22M12 2C9.2 4.9 7.8 8.2 7.8 12s1.4 7.1 4.2 10" '
         'fill="none" stroke="currentColor" stroke-width="1.8"/></svg>')

def up(lang): return "./" if LANG[lang]["dir"] == "" else "../"
def trainer_rel(lang): return up(lang) if lang == "ja" else up(lang) + "?lang=" + lang
def rel(from_lang, to_lang, fn): return up(from_lang) + LANG[to_lang]["dir"] + fn

def pages_of(lang):
    C = dict(CONTENT[lang].C)
    h = CONTENT[lang].HUB
    lis = "".join(
        f'<li><a href="./{f}"><span class="gi-num">{i + 1}</span><span class="gi-body">'
        f'<span class="gi-title">{C[f][0]}</span><span class="gi-desc">{h["items"][i]}</span></span></a></li>'
        for i, f in enumerate(ARTICLES))
    more = "".join(
        f'<li><a href="./{f}"><span class="gi-num">+</span><span class="gi-body">'
        f'<span class="gi-title">{C[f][0]}</span><span class="gi-desc">{h["more"][f]}</span></span></a></li>'
        for f in EXTRA)
    chart_row = (f'<li><a href="{trainer_rel(lang)}#chart"><span class="gi-num">{TABLE_ICON}</span><span class="gi-body">'
                 f'<span class="gi-title">{h["chart_title"]}</span><span class="gi-desc">{h["chart_desc"]}</span></span></a></li>')
    C[HUB] = (h["title"], h["desc"], f'<p class="lead">{h["intro"]}</p>'
              f'\n<h2>{h["glance"]}</h2>\n<ol class="guide-index">{chart_row}</ol>'
              f'\n<h2>{h["order"]}</h2>\n<ol class="guide-index">{lis}</ol>'
              f'\n<h2>{h["more_heading"]}</h2>\n<ol class="guide-index guide-more">{more}</ol>')
    assert set(C) == set(PAGES), set(C) ^ set(PAGES)
    return C

def page(lang, fn, C):
    L = LANG[lang]
    title, desc, body = C[fn]
    full_title = f"{title} | {L['short']}"
    if len(full_title) > 65: full_title = title
    url = BASE + L["dir"] + fn
    multi = len(ORDER) > 1
    alts = ""
    redirect = ""
    picker = ""
    if multi:
        alts = "\n".join(f'<link rel="alternate" hreflang="{l}" href="{BASE + LANG[l]["dir"] + fn}">' for l in ORDER)
        alts += f'\n<link rel="alternate" hreflang="x-default" href="{BASE + fn}">\n'
        relmap = json.dumps({l: rel(lang, l, fn) for l in ORDER})
        redirect = ("<script>(function(){try{var M=" + relmap + ",P='" + lang + "';"
                    "var w=localStorage.getItem('bjLang');"
                    "if(!M[w]){if(/bot|crawl|spider|slurp|mediapartners|google-inspectiontool|lighthouse/i.test(navigator.userAgent))return;"
                    "var n=((navigator.languages&&navigator.languages[0])||navigator.language||'').toLowerCase();"
                    "w=n.indexOf('ja')===0?'ja':n.indexOf('es')===0?'es':n.indexOf('ko')===0?'ko':n.indexOf('zh')===0?(/hant|tw|hk|mo/.test(n)?'zh-Hant':'zh-Hans'):'en';}"
                    "if(w!==P)location.replace(M[w]);}catch(e){}})();</script>\n")
        options = "".join(f'<option value="{l}" lang="{l}" data-href="{rel(lang, l, fn)}"{" selected" if l == lang else ""}>{LANG[l]["name"]}</option>' for l in ORDER)
        picker = f'\n  <label class="lang-picker" title="Language">{GLOBE}<select aria-label="Language / 言語" onchange="try{{localStorage.setItem(\'bjLang\',this.value)}}catch(e){{}}location.href=this.options[this.selectedIndex].dataset.href">{options}</select></label>'
    links = (f'<a href="{SITE}{L["dir"]}terms.html">{L["foot"]["privacy"]}</a>'
             f'<a href="{SITE}{L["dir"]}contact.html">{L["foot"]["contact"]}</a>')
    in_guide = fn in ARTICLES or fn in EXTRA
    badge = L["howto"] if fn == HOWTO else L["foot"]["guide"]
    back_href = f"./{HUB}" if in_guide else trainer_rel(lang)
    back_label = L["toc"] if in_guide else L["menu"]
    prog = ""
    after = ""
    if fn in ARTICLES:
        i_ = ARTICLES.index(fn)
        prog = (f'<div class="tut-prog" role="img" aria-label="{i_ + 1}/{len(ARTICLES)}">'
                + "".join('<i class="d"></i>' if k < i_ else ('<i class="c"></i>' if k == i_ else '<i></i>') for k in range(len(ARTICLES))) + '</div>')
        if i_ + 1 < len(ARTICLES):
            nf = ARTICLES[i_ + 1]
            after += (f'\n<a class="next-card" href="./{nf}"><span class="next-label">{L["next"]}</span>'
                      f'<span class="next-title">{C[nf][0]}</span></a>')
        else:
            after += f'\n<a class="next-card" href="{trainer_rel(lang)}"><span class="next-title">{L["finish"]}</span></a>'
        after += f'\n<p class="back-link"><a class="series-back" href="./{HUB}">{L["index"]}</a></p>'
    if fn in EXTRA:
        h = CONTENT[lang].HUB
        others = "".join(f'<li><a href="./{f}">{C[f][0]}</a></li>' for f in EXTRA if f != fn)
        after += (f'\n<h2>{h["more_heading"]}</h2>\n<ul class="more-list">{others}</ul>'
                  f'\n<p class="back-link"><a class="series-back" href="./{HUB}">{L["index"]}</a></p>')
    if fn == HOWTO:
        after = f'\n<a class="next-card" href="./{HUB}"><span class="next-title">{L["toguide"]}</span></a>'
    trainer_abs = BASE + ("" if lang == "ja" else "?lang=" + lang)
    crumbs = [(L["foot"]["trainer"], trainer_abs)]
    if fn != HUB: crumbs.append((L["foot"]["guide"], BASE + L["dir"] + HUB))
    crumbs.append((title, url))
    graph = [{"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(crumbs)]}]
    if fn == HUB:
        graph.append({"@type": "CollectionPage", "name": title, "description": desc, "inLanguage": lang, "url": url})
    else:
        person = {"@type": "Person", "name": "happytaro0103", "url": "https://github.com/happytaro0103"}
        graph.append({"@type": "Article", "headline": title, "description": desc, "inLanguage": lang, "url": url,
                      "mainEntityOfPage": url, "image": BASE + "icon-512.png?v=" + ICON_VER, "datePublished": PUBLISHED,
                      "dateModified": TODAY, "author": person, "publisher": person})
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("</", "<\\/")
    u = up(lang)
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
{alts}<meta property="og:type" content="article">
<meta property="og:site_name" content="{L['parent']}">
<meta property="og:locale" content="{L['locale']}">
<meta property="og:title" content="{full_title}">
<meta property="og:description" content="{html.escape(desc, quote=True)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}icon-512.png?v={ICON_VER}">
<meta name="twitter:card" content="summary">
<link rel="icon" href="{u}icon-192.png?v={ICON_VER}">
<link rel="stylesheet" href="{u}guide.css?v={CSS_VER}">
<script type="application/ld+json">{ld}</script>
{redirect}<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-8958269603705149" crossorigin="anonymous"></script>
</head>
<body>
<header class="site">
  <div class="site-title"><a class="site-parent" href="{SITE}{L["dir"]}">{L["parent"]}</a><span class="sep"> / </span><a class="crumb-app" href="{trainer_rel(lang)}">{L["app"]}</a><span class="sep"> / </span><span class="crumb-cur">{badge}</span></div>
  <div class="play-header"><a class="back-btn" href="{back_href}">{back_label}</a>{prog}<span class="mode-badge">{badge}</span></div>
</header>
<div class="page-content">
<main>
<article>
<h1>{title}</h1>
{body.strip()}
</article>{after}
</main>
<p class="disclaimer">{L['disc']}</p>
</div>
<footer>
  <p class="footer-links">{links}</p>{picker}
</footer>
<script>
/* 2本指・ダブルタップでの拡大の無効化（文字の大きさはトレーナーの設定画面で変え、ここでは保存された大きさを使う） */
(function(){{
['gesturestart','gesturechange','gestureend'].forEach(function(t){{document.addEventListener(t,function(e){{e.preventDefault();}},{{passive:false}});}});
document.addEventListener('touchmove',function(e){{if(e.touches.length>1)e.preventDefault();}},{{passive:false}});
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
    C = pages_of(lang)
    d = os.path.join(REPO, LANG[lang]["dir"])
    os.makedirs(d, exist_ok=True)
    for fn in PAGES:
        # 本文中の「⚙」は、トレーナーの歯車アイコンと同じ線画に置き換える
        open(os.path.join(d, fn), "w").write(page(lang, fn, C).replace("⚙", GEAR_SVG))

# ---- sitemap ----
sm = ['<?xml version="1.0" encoding="UTF-8"?>',
      '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
groups = [[BASE + ("" if l == "ja" else "?lang=" + l) for l in ORDER]] + [[BASE + LANG[l]["dir"] + fn for l in ORDER] for fn in PAGES]
for g in groups:
    alt = "".join(f'\n    <xhtml:link rel="alternate" hreflang="{l}" href="{x.replace("&", "&amp;")}"/>' for l, x in zip(ORDER, g)) if len(ORDER) > 1 else ""
    for x in g:
        sm.append(f"  <url>\n    <loc>{x.replace('&', '&amp;')}</loc>\n    <lastmod>{TODAY}</lastmod>{alt}\n  </url>")
sm.append("</urlset>\n")
open(os.path.join(REPO, "sitemap.xml"), "w").write("\n".join(sm))
print("generated", len(ORDER) * len(PAGES), "pages")
