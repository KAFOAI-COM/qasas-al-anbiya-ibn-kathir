#!/usr/bin/env python3
"""Build every page, sitemap.xml and the video table in README.md.

    python3 tools/build.py

Videos are in tools/videos.json, page text in tools/content.py, verses in tools/ayat.json.
"""
import json, re, sys
from datetime import date
from html import escape
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from content import HOME, LABELS, LANGS, NAMES, PAGES, PLAN, STORIES, UI

ROOT = Path(__file__).resolve().parent.parent
BASE = "https://kafoai-com.github.io/qasas-al-anbiya-ibn-kathir/"
VERIFY = '<meta name="google-site-verification" content="v9fUijLBt_KIkuDoVSIpeOVAk5k5DiW9aT2PvotSc_4" />\n'
DATA = json.loads((ROOT / "tools/videos.json").read_text(encoding="utf-8"))
AYAT = json.loads((ROOT / "tools/ayat.json").read_text(encoding="utf-8"))
CHANNEL = DATA["channel"]
FACEBOOK = DATA["facebook"]
FILMS = {(f["story"], f["lang"]): f for f in DATA["films"]}
RETOLD = {(f["story"], f["lang"]): f for f in DATA.get("retold", [])}  # a second film that retells the story
LOCALE = {"ar": "ar_AR", "en": "en_US", "fr": "fr_FR", "es": "es_ES", "hi": "hi_IN", "ms": "ms_MY", "id": "id_ID"}
PUBLISHER = {"@type": "Organization", "name": "قصص الأنبياء لابن كثير", "url": CHANNEL}
BOOK = {"@type": "Book", "name": "البداية والنهاية", "alternateName": "Al-Bidaya wa'l-Nihaya", "inLanguage": "ar",
        "author": {"@type": "Person", "name": "ابن كثير", "alternateName": "Ibn Kathir", "deathDate": "1373"}}


def shorts(story, lang):
    return [s for s in DATA["shorts"] if (s["story"], s["lang"]) == (story, lang)]


def label(s):
    return LABELS.get(s["id"]) or re.sub(r"\s*#\S+", "", s["title"]).split(" | ")[0].strip()


def has_page(story, lang):
    return lang in PAGES[story] and ((story, lang) in FILMS or bool(shorts(story, lang)))


def path(lang, story=None):
    return ("" if lang == "ar" else lang + "/") + (story + ".html" if story else "")


def rel(src, dst, story=None):
    """Link from a page in language src to a page in language dst."""
    if src == dst:
        return story + ".html" if story else "./"
    return ("" if src == "ar" else "../") + path(dst, story) or "./"


def versions(story):
    return [l for l in LANGS if story is None or has_page(story, l)]


def watch(vid, t=None):
    return f"https://www.youtube.com/watch?v={vid}" + (f"&amp;t={t}s" if t is not None else "")


def head(lang, story, title, desc, image, ld):
    url = BASE + path(lang, story)
    langs = versions(story)
    alts = "".join(f'<link rel="alternate" hreflang="{l}" href="{BASE + path(l, story)}">\n' for l in langs) if len(langs) > 1 else ""
    if alts:
        alts += f'<link rel="alternate" hreflang="x-default" href="{BASE + path("ar", story)}">\n'
    t, d = escape(title), escape(desc)
    rtl = ' dir="rtl"' if lang == "ar" else ""
    switch = " · ".join(f'<a href="{rel(lang, l, story)}" lang="{l}" hreflang="{l}">{NAMES[l]}</a>' for l in langs if l != lang)
    return f"""<!DOCTYPE html>
<html lang="{lang}"{rtl}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title>
<meta name="description" content="{d}">
{VERIFY if lang == "ar" and not story else ""}<link rel="canonical" href="{url}">
{alts}<meta property="og:type" content="{'video.other' if story else 'website'}">
<meta property="og:site_name" content="{escape(UI[lang]['series'])}">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:locale" content="{LOCALE[lang]}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="https://i.ytimg.com/vi/{image}/hqdefault.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="{'' if lang == 'ar' else '../'}style.css">
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=2)}
</script>
</head>
<body>
<main>
  <p class="lang">{switch}</p>
"""


def short_list(items):
    return "\n".join(f'      <li><a href="https://www.youtube.com/shorts/{s["id"]}">{escape(label(s), quote=False)}</a></li>' for s in items)


def language_playlist(lang):
    return f'<a href="https://www.youtube.com/playlist?list={DATA["language_playlists"][lang]}">{UI[lang]["language_playlist"]}</a>'


def video_object(film, desc, lang):
    return {"@type": "VideoObject", "name": film["title"], "description": desc, "inLanguage": lang,
            "thumbnailUrl": f"https://i.ytimg.com/vi/{film['id']}/hqdefault.jpg", "uploadDate": film["uploaded"], "duration": film["duration"],
            "embedUrl": f"https://www.youtube.com/embed/{film['id']}", "url": watch(film["id"]), "isBasedOn": BOOK, "publisher": PUBLISHER}


def chapter_list(film, chapters):
    return "\n".join(f'      <li><a href="{watch(film["id"], t)}">{c}</a></li>' for t, c in chapters)


def story_page(story, lang):
    p, ui = PAGES[story][lang], UI[lang]
    film, clips = FILMS.get((story, lang)), shorts(story, lang)
    main = film or clips[0]
    crumbs = {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": ui["series"], "item": BASE + path(lang)},
        {"@type": "ListItem", "position": 2, "name": p["crumb"], "item": BASE + path(lang, story)}]}
    graph = [crumbs]
    if film:
        graph.insert(0, video_object(film, p["desc"], lang))
    retold = RETOLD.get((story, lang))
    if retold:
        graph.insert(-1, video_object(retold, p["retold"]["intro"], lang))
    out = head(lang, story, p["title"], p["desc"], main["id"], {"@context": "https://schema.org", "@graph": graph})
    name = p["h1"] if film else label(main)
    out += f"""  <p class="series"><a href="./">{escape(ui['series'], quote=False)}</a></p>
  <h1>{p['h1']}</h1>
  <p class="claim">{p['claim']}</p>

  <div class="player{'' if film else ' upright'}"><iframe src="https://www.youtube.com/embed/{main['id']}" title="{escape(name)}" allowfullscreen loading="lazy"></iframe></div>
  <p class="credit"><a href="{watch(main['id'])}">{ui['watch']}</a> · <a href="https://www.youtube.com/playlist?list={DATA['playlists'][story]}">{ui['playlist']}</a></p>
"""
    if retold:
        r = p["retold"]
        out += f"""
  <section>
    <h2>{r['h']}</h2>
    <p>{r['intro']}</p>
    <div class="player"><iframe src="https://www.youtube.com/embed/{retold['id']}" title="{escape(retold['title'])}" allowfullscreen loading="lazy"></iframe></div>
    <p class="credit"><a href="{watch(retold['id'])}">{ui['watch']}</a></p>
    <ul>
{chapter_list(retold, r['chapters'])}
    </ul>
    <p class="credit">{r['source']}</p>
  </section>
"""
    out += f"""
  <section>
    <h2>{p['qh']}</h2>
"""
    for q, a in p["qa"]:
        out += f"    <h3>{q}</h3>\n    <p>{a}</p>\n"
    out += f'    <p class="credit">{p["qsrc"]}</p>\n  </section>\n'
    if clips:
        out += f'\n  <section>\n    <h2>{ui["shorts"]}</h2>\n    <ul>\n{short_list(clips)}\n    </ul>\n  </section>\n'
    if film and p.get("chapters"):
        rows = chapter_list(film, p["chapters"])
        out += f'\n  <section>\n    <h2>{ui["chapters"]}</h2>\n    <ul>\n{rows}\n    </ul>\n  </section>\n'
    out += f'\n  <section>\n    <h2>{ui["verses"]}</h2>\n'
    for a, r in zip(AYAT[story], p["refs"], strict=True):
        if not film:  # the part after the dot names who recites in the film
            r = r.split(" · ")[0]
        out += f'    <p class="ayah" lang="ar" dir="rtl">{a}</p>\n    <p class="ayah-ref">{r}</p>\n'
    out += f'    <p class="credit">{ui["tanzil"]}</p>\n  </section>\n\n  <section>\n    <h2>{ui["source"]}</h2>\n'
    out += "".join(f"    <p>{s}</p>\n" for s in (p["source"] if film else p.get("source_no_film", p["source"])) + [ui["ai"]])
    return out + f"""  </section>

  <footer><a href="./">{ui['all']}</a> · {language_playlist(lang)} · <a href="{CHANNEL}">{ui['channel']}</a> · <a href="{FACEBOOK}">Facebook</a></footer>
</main>
</body>
</html>
"""


def home_page(lang):
    h, ui = HOME[lang], UI[lang]
    have = [s for s in STORIES if has_page(s, lang)]
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": h["title"], "description": h["desc"], "url": BASE + path(lang),
          "inLanguage": lang, "about": BOOK, "publisher": PUBLISHER,
          "mainEntity": {"@type": "ItemList", "numberOfItems": len(have), "itemListElement": [
              {"@type": "ListItem", "position": i, "name": PAGES[s][lang]["crumb"], "url": BASE + path(lang, s)} for i, s in enumerate(have, 1)]}}
    first = FILMS.get((have[0], lang)) or shorts(have[0], lang)[0]
    out = head(lang, None, h["title"], h["desc"], first["id"], ld)
    out += f"""  <h1>{h['h1']}</h1>
  <p class="claim">{h['claim']}</p>

  <section>
    <h2>{h['lead_h']}</h2>
    <p>{h['lead'].format(channel=CHANNEL)}</p>
    <p>{language_playlist(lang)}</p>
"""
    for s in have:
        film = FILMS.get((s, lang))
        links = [f'<a href="{path("ar", s)}">{h["page"]}</a>'] + ([f'<a href="{watch(film["id"])}">{h["film"]}</a>'] if film else [])
        if (s, lang) in RETOLD:
            links.append(f'<a href="{watch(RETOLD[s, lang]["id"])}">{PAGES[s][lang]["retold"]["film"]}</a>')
        links.append(f'<a href="https://www.youtube.com/playlist?list={DATA["playlists"][s]}">{ui["playlist"]}</a>')
        out += f'    <h3><a href="{path("ar", s)}">{PAGES[s][lang]["name"]}</a></h3>\n    <p>{" · ".join(links)}</p>\n'
        if shorts(s, lang):
            out += f"    <ul>\n{short_list(shorts(s, lang))}\n    </ul>\n"
    out += "  </section>\n"
    if "list_h" in h:
        rows = ""
        for ar, en, key in PLAN:
            name = ar if lang == "ar" else en
            rows += f'    <li><a href="{key}.html">{PAGES[key][lang]["name"]}</a></li>\n' if key and has_page(key, lang) else f'    <li><span class="soon">{name}</span></li>\n'
        out += f'\n  <section>\n    <h2>{h["list_h"]}</h2>\n    <p>{h["soon"]}</p>\n    <ol>\n{rows}    </ol>\n  </section>\n'
    out += f'\n  <section>\n    <h2>{h["faq_h"]}</h2>\n' + "".join(f"    <h3>{q}</h3>\n    <p>{a}</p>\n" for q, a in h["faq"])
    return out + f"""  </section>

  <footer>{language_playlist(lang)} · <a href="{CHANNEL}">{ui['channel']}</a> · <a href="{FACEBOOK}">Facebook</a></footer>
</main>
</body>
</html>
"""


def write(rel_path, text):
    """Write a page; return True if it changed."""
    f = ROOT / rel_path
    f.parent.mkdir(exist_ok=True)
    if f.exists() and f.read_text(encoding="utf-8") == text:
        return False
    f.write_text(text, encoding="utf-8")
    return True


def main():
    old = dict(re.findall(r"<loc>(.*?)</loc>\s*<lastmod>(.*?)</lastmod>", (ROOT / "sitemap.xml").read_text(encoding="utf-8")))
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
    count = 0
    for story in [None] + STORIES:
        for lang in versions(story):
            file = path(lang, story)
            if not story:
                file += "index.html"
            changed = write(file, story_page(story, lang) if story else home_page(lang))
            loc, count = BASE + path(lang, story), count + 1
            day = date.today().isoformat() if changed or loc not in old else old[loc]
            xml += f"  <url>\n    <loc>{loc}</loc>\n    <lastmod>{day}</lastmod>\n"
            for l in versions(story) + ["x-default"]:
                xml += f'    <xhtml:link rel="alternate" hreflang="{l}" href="{BASE + path("ar" if l == "x-default" else l, story)}"/>\n'
            xml += "  </url>\n"
    write("sitemap.xml", xml + "</urlset>\n")

    rows = "| | " + " | ".join(NAMES[l] for l in LANGS) + " |\n|---|" + "---|" * len(LANGS) + "\n"
    for s in STORIES:
        cells = []
        for l in LANGS:
            c = [f"[Page]({BASE + path(l, s)})"] if has_page(s, l) else []
            if (s, l) in FILMS:
                c.append(f"[Film](https://youtu.be/{FILMS[s, l]['id']})")
            if (s, l) in RETOLD:
                c.append(f"[Story film](https://youtu.be/{RETOLD[s, l]['id']})")
            if shorts(s, l):
                c.append("Shorts " + " ".join(f"[{i}](https://www.youtube.com/shorts/{v['id']})" for i, v in enumerate(shorts(s, l), 1)))
            cells.append(" · ".join(c))
        rows += f"| [{PAGES[s]['ar']['crumb']} / {PAGES[s]['en']['crumb']}](https://www.youtube.com/playlist?list={DATA['playlists'][s]}) | " + " | ".join(cells) + " |\n"
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    write("README.md", re.sub(r"(<!-- videos -->\n).*?(<!-- /videos -->)", lambda m: m[1] + rows + m[2], readme, flags=re.S))
    print(f"{count} pages, {len(FILMS) + len(RETOLD)} films, {len(DATA['shorts'])} Shorts")


if __name__ == "__main__":
    main()
