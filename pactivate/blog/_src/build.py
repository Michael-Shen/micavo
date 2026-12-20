#!/usr/bin/env python3
"""Builds the Pactivate blog from posts/*.html. Standard library only.

Usage (from anywhere):  python3 pactivate/blog/_src/build.py
See BLOG_GUIDE.md beside this file.
"""
import html, json, math, re, sys
from pathlib import Path

SRC = Path(__file__).resolve().parent
BLOG = SRC.parent
PACT = BLOG.parent
ROOT = PACT.parent
SITE = "https://micavo.app"
BASE = f"{SITE}/pactivate"

# The product call to action for every article. Change it here, then build.
CTA = {
    "title": "先完成，再自由。",
    "text": "了解 Pactivate 沛約如何把滑手機的動力，轉化為完成學習任務的動力。",
    "button": "了解 Pactivate 沛約",
    "url": f"{BASE}/",
    "note": "揭露：Pactivate 是本站（Micavo）自家開發的產品。",
}
CATEGORIES = ["全民英檢與英文學習", "親子教育", "手機使用管理", "學習習慣"]

e = lambda s: html.escape(s, quote=True)


def load():
    posts = []
    for path in sorted((SRC / "posts").glob("*.html")):
        text = path.read_text(encoding="utf-8")
        m = re.match(r"\s*<!--meta\s*(\{.*?\})\s*-->(.*)", text, re.S)
        if not m:
            sys.exit(f"{path.name}: missing <!--meta {{...}} --> block")
        p = json.loads(m.group(1))
        p["slug"], p["body"] = path.stem, m.group(2).strip()
        for key in ("title", "seo_title", "description", "summary", "category", "date", "image", "alt", "related"):
            if not p.get(key):
                sys.exit(f"{path.name}: missing '{key}'")
        if p["category"] not in CATEGORIES:
            sys.exit(f"{path.name}: unknown category {p['category']}")
        if not (PACT / p["image"]).is_file():
            sys.exit(f"{path.name}: image not found: {p['image']}")
        chars = len(re.findall(r"[\u4e00-\u9fff]", re.sub(r"<[^>]+>", "", p["body"])))
        p["chars"], p["minutes"] = chars, max(1, math.ceil(chars / 400))
        posts.append(p)
    # Drafts are not written, listed or put in the sitemap.
    live = [p for p in posts if not p.get("draft")]
    live.sort(key=lambda p: (p["date"], -p.get("order", 0)), reverse=True)
    return live


def shell(title, description, url, og_type, image, body, jsonld):
    ld = json.dumps(jsonld, ensure_ascii=False).replace("<", "\\u003c")
    return f"""<!doctype html>
<html lang="zh-Hant">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(title)}</title>
  <meta name="description" content="{e(description)}">
  <link rel="canonical" href="{url}">
  <meta property="og:title" content="{e(title)}">
  <meta property="og:description" content="{e(description)}">
  <meta property="og:type" content="{og_type}">
  <meta property="og:site_name" content="Micavo">
  <meta property="og:locale" content="zh_TW">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{image}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="theme-color" content="#161c18">
  <link rel="icon" type="image/png" sizes="48x48" href="/pactivate/assets/icon-48.png">
  <link rel="apple-touch-icon" href="/pactivate/assets/icon-180.png">
  <link rel="stylesheet" href="/pactivate/styles.css">
  <link rel="stylesheet" href="/pactivate/brand.css">
  <link rel="stylesheet" href="/pactivate/blog/blog.css">
  <script type="application/ld+json">{ld}</script>
  <script async src="https://www.googletagmanager.com/gtag/js?id=G-PF5PE9BXFT"></script>
  <script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-PF5PE9BXFT');</script>
</head>
<body>
  <a class="skip" href="#main">跳到主要內容</a>
  <header class="site-header">
    <a class="brand" href="/pactivate/" aria-label="沛約 Pactivate 首頁"><img class="brand-mark" src="/pactivate/assets/icon-180.png" width="34" height="34" alt=""><span>沛約 Pactivate</span></a>
    <nav aria-label="主要導覽">
      <a class="nav-hub" href="/pactivate/blog/">學習指南</a>
      <a href="/pactivate/">官網首頁</a>
    </nav>
  </header>
  <main id="main">
{body}
  </main>
  <footer><a class="brand" href="/pactivate/"><img class="brand-mark" src="/pactivate/assets/icon-180.png" width="34" height="34" alt=""><span>沛約 Pactivate</span></a><p>由 Micavo 打造，讓科技幫助你採取行動。</p><div><a href="/pactivate/blog/">學習與手機管理指南</a><a href="/pactivate/privacy.html">隱私權政策</a><a href="/pactivate/terms.html">服務條款</a><a href="mailto:support@micavo.app">聯絡我們</a></div><small>© 2026 Micavo. All rights reserved.</small></footer>
</body>
</html>
"""


def card(p, level="h2"):
    return (f'<article class="post-card" data-category="{e(p["category"])}"><img src="/pactivate/{p["image"]}" width="960" height="640" loading="lazy" alt="{e(p["alt"])}">'
            f'<div><p class="post-cat">{e(p["category"])}</p><{level}><a href="/pactivate/blog/{p["slug"]}/">{e(p["title"])}</a></{level}>'
            f'<p>{e(p["summary"])}</p><span class="post-more" aria-hidden="true">閱讀文章 →</span></div></article>')


def cta():
    return (f'<aside class="post-cta"><h2>{CTA["title"]}</h2><p>{CTA["text"]}</p>'
            f'<a class="button" href="{CTA["url"]}">{CTA["button"]}</a><small>{CTA["note"]}</small></aside>')


def video(p):
    """Optional: "youtube": "<watch, youtu.be, shorts or embed URL>" in the meta block."""
    url = p.get("youtube")
    if not url:
        return ""
    m = re.search(r"(?:youtu\.be/|[?&]v=|/embed/|/shorts/)([\w-]{11})(?![\w-])", url)
    if not m:
        sys.exit(f"{p['slug']}: not a YouTube video URL: {url}")
    title = e(p.get("youtube_title") or p["title"])
    return (f'<section class="post-video"><h2>相關影片</h2><iframe src="https://www.youtube-nocookie.com/embed/{m.group(1)}" '
            f'title="{title}" loading="lazy" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>'
            f'<p><a href="{e(url)}" rel="noopener">在 YouTube 觀看</a></p></section>')


def article(p, by_slug):
    url = f"{BASE}/blog/{p['slug']}/"
    image = f"{BASE}/{p['image']}"
    related = [by_slug[s] for s in p["related"] if s in by_slug]
    jsonld = {
        "@context": "https://schema.org", "@type": "BlogPosting", "headline": p["title"],
        "description": p["description"], "image": image, "inLanguage": "zh-Hant",
        "datePublished": p["date"], "dateModified": p.get("updated", p["date"]),
        "mainEntityOfPage": url,
        "author": {"@type": "Organization", "name": "Pactivate 開發團隊", "url": f"{BASE}/"},
        "publisher": {"@type": "Organization", "name": "Micavo", "url": f"{SITE}/"},
    }
    y, m, d = p["date"].split("-")
    body = f"""    <article class="post">
      <nav class="crumbs" aria-label="麵包屑"><a href="/pactivate/">Pactivate</a> › <a href="/pactivate/blog/">學習與手機管理指南</a> › <span>{e(p["category"])}</span></nav>
      <h1>{e(p["title"])}</h1>
      <p class="post-summary">{e(p["summary"])}</p>
      <p class="post-meta">Pactivate 開發團隊 · <time datetime="{p["date"]}">{y} 年 {int(m)} 月 {int(d)} 日</time> · 約 {p["minutes"]} 分鐘</p>
      <img class="post-cover" src="/pactivate/{p["image"]}" width="960" height="640" alt="{e(p["alt"])}">
{p["body"]}
      {video(p)}
      {cta()}
    </article>
    <section class="related" aria-labelledby="related-title"><h2 id="related-title">延伸閱讀</h2><div class="post-grid">{"".join(card(r, "h3") for r in related)}</div></section>"""
    return shell(p["seo_title"], p["description"], url, "article", image, body, jsonld)


def index(posts):
    url = f"{BASE}/blog/"
    title = "學習與手機管理指南｜沛約 Pactivate"
    desc = "全民英檢與英文學習、親子手機約定、iPhone 使用時間管理與每日學習習慣的實用文章。"
    jsonld = {"@context": "https://schema.org", "@type": "Blog", "name": "學習與手機管理指南", "url": url, "inLanguage": "zh-Hant"}
    # Buttons start hidden: without JavaScript every article simply shows.
    filters = "".join(f'<button type="button" data-filter="{e(c)}" aria-pressed="{"true" if not c else "false"}">{e(c or "全部文章")}</button>'
                      for c in [""] + CATEGORIES)
    cards = "".join(card(p) for p in posts)
    body = f"""    <div class="hub">
      <p><a class="text-link" href="/pactivate/">← 返回 Pactivate 官網</a></p>
      <h1>學習與手機管理指南</h1>
      <p class="lead">探索英文學習、專注力與手機使用習慣，讓每天的成長更有方向。</p>
      <div class="filters" role="group" aria-label="文章分類" hidden>{filters}</div>
      <div class="post-grid">{cards}</div>
    </div>
    <script src="/pactivate/blog/filter.js" defer></script>"""
    return shell(title, desc, url, "website", f"{BASE}/assets/og-pactivate.jpg", body, jsonld)


def replace_between(path, name, content):
    start, end = f"<!-- {name}:start -->", f"<!-- {name}:end -->"
    text = path.read_text(encoding="utf-8")
    if start not in text or end not in text:
        sys.exit(f"{path}: markers {name} not found")
    head, rest = text.split(start, 1)
    tail = rest.split(end, 1)[1]
    path.write_text(f"{head}{start}\n{content}\n{end}{tail}", encoding="utf-8")


def main():
    posts = load()
    by_slug = {p["slug"]: p for p in posts}
    for p in posts:
        out = BLOG / p["slug"] / "index.html"
        out.parent.mkdir(exist_ok=True)
        out.write_text(article(p, by_slug), encoding="utf-8")
    (BLOG / "index.html").write_text(index(posts), encoding="utf-8")
    replace_between(PACT / "index.html", "blog", '<div class="post-grid">' + "".join(card(p, "h3") for p in posts[:3]) + "</div>")
    newest = max(p.get("updated", p["date"]) for p in posts)
    urls = [(f"{BASE}/blog/", newest)] + [(f"{BASE}/blog/{p['slug']}/", p.get("updated", p["date"])) for p in posts]
    replace_between(ROOT / "sitemap.xml", "pactivate-blog",
                    "\n".join(f"  <url>\n    <loc>{u}</loc>\n    <lastmod>{d}</lastmod>\n  </url>" for u, d in urls))
    for p in posts:
        print(f"{p['slug']}: {p['chars']} 中文字, {p['minutes']} min")


if __name__ == "__main__":
    main()
