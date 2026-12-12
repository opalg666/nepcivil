"""Build Nirman Diary for GitHub Pages.

Run from the repository root:  python3 tools/build.py
Inputs (edit these, never the generated files):
  tools/template.html     home page template
  tools/data/daily.json   daily news posts (newest date = "Today's posts")
  tools/data/pulse.json   Nepal pulse headlines (newest first)
  tools/data/lead.json    hero lead story
  tools/data/library.json evergreen explainer library
Outputs (generated, overwritten every build):
  index.html, posts.json, p/*.html, sitemap.xml, robots.txt, 404.html, .nojekyll
"""
import json, os, re, html, datetime, glob

BASE = "https://opalg666.github.io/nepcivil/"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = lambda f: json.load(open(os.path.join(ROOT, "tools", "data", f), encoding="utf-8"))
esc = lambda s: html.escape(str(s), quote=True)
js = lambda o: json.dumps(o, ensure_ascii=False).replace("</", "<\\/")

daily = D("daily.json"); pulse = D("pulse.json"); lead = D("lead.json"); library = D("library.json")

# ---------- Markdown posts written by hand: tools/posts/*.md ----------
def md_inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?!\w)", r"<i>\1</i>", t)
    t = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", r'<a href="\2">\1</a>', t)
    return t

def md_to_html(text):
    out, para, lst, box = [], [], None, False
    def flush():
        nonlocal para, lst
        if para: out.append("<p>" + md_inline(" ".join(para)) + "</p>"); para = []
        if lst: out.append("<ul>" + "".join(f"<li>{md_inline(i)}</li>" for i in lst) + "</ul>"); lst = None
    for raw in text.splitlines():
        line = raw.rstrip()
        if not line.strip(): flush(); continue
        if line.startswith(":::box"):
            flush(); title = line[6:].strip() or "Takeaway"
            out.append(f'<div class="box"><h3>{md_inline(title)}</h3>'); box = True; continue
        if line.strip() == ":::" and box:
            flush(); out.append("</div>"); box = False; continue
        if line.startswith("### "): flush(); out.append(f"<h3>{md_inline(line[4:])}</h3>"); continue
        if line.startswith("## "): flush(); out.append(f"<h2>{md_inline(line[3:])}</h2>"); continue
        if line.startswith("> "): flush(); out.append(f"<blockquote>{md_inline(line[2:])}</blockquote>"); continue
        if re.match(r"^\s*[-*] ", line):
            if para: flush()
            lst = (lst or []) + [re.sub(r"^\s*[-*] ", "", line)]; continue
        if lst: flush()
        para.append(line.strip())
    flush()
    if box: out.append("</div>")
    return "".join(out)

def load_md_posts():
    posts = []
    for f in sorted(glob.glob(os.path.join(ROOT, "tools", "posts", "*.md"))):
        if os.path.basename(f).startswith("_"): continue
        raw = open(f, encoding="utf-8").read().replace("\r\n", "\n")
        m = re.match(r"^---\n(.*?)\n---\n(.*)$", raw, re.S)
        assert m, f"{f}: missing the --- header block at the top"
        meta, body = {}, m.group(2)
        sources = []
        for line in m.group(1).splitlines():
            if not line.strip(): continue
            if line.lstrip().startswith("- ") and "source" in meta:
                item = line.lstrip()[2:].strip()
                mm = re.match(r"^(.*?)\s*\|\s*(https?://\S+)$", item) or re.match(r"^(https?://\S+)$", item)
                sources.append([mm.group(1), mm.group(2)] if mm and mm.lastindex == 2 else [item, item]); continue
            k, _, v = line.partition(":")
            meta[k.strip().lower()] = v.strip().strip('"')
        slug = meta.get("slug") or re.sub(r"^\d{4}-\d{2}-\d{2}-", "", os.path.splitext(os.path.basename(f))[0])
        for k in ("title", "date", "category", "summary"):
            assert meta.get(k), f"{f}: '{k}:' is missing in the header"
        datetime.date.fromisoformat(meta["date"])
        posts.append({"slug": slug, "date": meta["date"], "time": meta.get("time", "09:00"), "cat": meta["category"],
                      "title": meta["title"], "dek": meta["summary"], "body": md_to_html(body), "src": sources,
                      **({"art": meta["image"]} if meta.get("image") else {})})
    return posts

daily = daily + load_md_posts()

slugs = [p["slug"] for p in daily + library]
dup = {s for s in slugs if slugs.count(s) > 1}
assert not dup, f"duplicate slugs: {dup}"
for p in daily:
    for k in ("slug", "date", "time", "cat", "title", "dek", "body"):
        assert p.get(k), f"daily post missing {k}: {p.get('slug')}"
    p["words"] = len(re.sub(r"<[^>]+>", " ", p["body"]).split())
    p["read"] = max(1, round(p["words"] / 200))
    p.setdefault("art", {"Hydropower": "hydro", "Water & environment": "hydro", "Tunnels & roads": "tunnel", "Bridges": "bridge", "Structural": "structural", "Materials": "structural", "Construction management": "manage", "Careers": "careers"}.get(p["cat"], "summit"))

latest = max(p["date"] for p in daily)
today = sorted([p for p in daily if p["date"] == latest], key=lambda p: p["time"])
older = sorted([p for p in daily if p["date"] != latest], key=lambda p: (p["date"], p["time"]), reverse=True)
pulse = sorted(pulse, key=lambda x: x["d"], reverse=True)[:8]

# ---------- index.html ----------
t = open(os.path.join(ROOT, "tools", "template.html"), encoding="utf-8").read()
lead_html = (f'<span class="tag">{esc(lead["tag"])}</span>\n      <h1>{esc(lead["title"])}</h1>\n      <p>{esc(lead["summary"])}</p>\n'
             f'      <p class="meta">Updated {datetime.date.fromisoformat(lead["updated"]).strftime("%d %B %Y").lstrip("0")} · Sources: {esc(lead["sources"])}</p>\n      ')
t = t.replace("<!--@@LEAD@@-->", lead_html).replace("@@LEADSLUG@@", esc(lead["slug"]))
t = t.replace("/*@@PULSE@@*/[]", js(pulse)).replace("/*@@POSTS@@*/[]", js(today))
for k in ("p", "x", "t"):
    t = t.replace('href="#post-${esc(%s.slug)}"' % k, 'href="p/${esc(%s.slug)}.html"' % k)
t = t.replace("<title>Nirman Diary</title>", f'<title>Nirman Diary</title>\n<link rel="canonical" href="{BASE}">', 1)
open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(t)

# ---------- posts.json (older daily posts + library) ----------
lib_out = [{**p, "date": "", "time": ""} for p in library]
json.dump(older + lib_out, open(os.path.join(ROOT, "posts.json"), "w", encoding="utf-8"), ensure_ascii=False)

CSS = """:root{color-scheme:light dark;--bg:light-dark(#fff,#0b1220);--ink:light-dark(#111827,#e8ecf3);--mute:light-dark(#4b5563,#a3adbf);--blue:light-dark(#0a3a8c,#8fb0ff);--deep:#0a2a63;--red:light-dark(#c8102e,#ff6b7d);--soft:light-dark(#eef2f8,#131d31);--rule:light-dark(#d8dee8,#25314a)}
*{box-sizing:border-box;min-width:0}body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.65 "Source Serif 4",Georgia,serif;overflow-x:clip}
h1,h2,h3,nav,.meta,.tag,.btn{font-family:Archivo,system-ui,sans-serif}a{color:var(--blue)}
header{border-bottom:1px solid var(--rule)}header .w{max-width:1240px;margin:0 auto;padding:0 max(16px,4vw);display:flex;align-items:center;gap:16px;min-height:64px;flex-wrap:wrap}
.logo{font:800 22px Archivo,sans-serif;color:var(--ink);text-decoration:none}.logo b{color:var(--red)}
header nav{display:flex;gap:4px;margin-left:auto;flex-wrap:wrap}header nav a{color:var(--ink);text-decoration:none;font-weight:600;font-size:15px;padding:10px}
.phead{background:var(--deep);color:#fff}.phead .w{max-width:820px;margin:0 auto;padding:clamp(28px,5vw,56px) max(16px,4vw)}
.phead h1{font-size:clamp(30px,4.4vw,46px);line-height:1.08;margin:10px 0 14px}.phead p{color:#dbe4f5;font-size:18px;margin:0 0 12px}.phead .meta{color:#b9c7e3;font-size:13px}.tag{color:#ffb3bd;font-size:13px;font-weight:700}
.body{max-width:820px;margin:0 auto;padding:32px max(16px,4vw) 56px}.body h2{font-size:26px;margin:34px 0 10px;line-height:1.15}
.body blockquote{margin:24px 0;padding:6px 0 6px 18px;border-left:4px solid var(--red);font-style:italic;font-size:19px}
.box{background:var(--soft);border-radius:10px;padding:18px 20px;margin:24px 0}.box h3{margin:0 0 8px;font-size:17px}
.src{border-top:1px solid var(--rule);margin-top:36px;padding-top:16px;font-size:15px}
.ad{display:grid;place-items:center;border:1px dashed var(--rule);border-radius:6px;background:var(--soft);color:var(--mute);font:500 13px Archivo,sans-serif;min-height:120px;margin:24px 0}
.rel{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}.rel a{display:block;border:1px solid var(--rule);border-radius:10px;padding:14px;text-decoration:none;color:var(--ink)}.rel a b{font:700 17px/1.3 Archivo,sans-serif;display:block}
@media(max-width:640px){.rel{grid-template-columns:minmax(0,1fr)}}
footer{border-top:1px solid var(--rule);font:500 14px Archivo,sans-serif;color:var(--mute)}footer .w{max-width:1240px;margin:0 auto;padding:24px max(16px,4vw);display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap}footer a{color:var(--mute)}"""

def page(p, related):
    url = f"{BASE}p/{p['slug']}.html"
    date = p.get("date") or "2026-12-12"
    body = p["body"]
    body = re.sub(r"(</p>[\s\S]*?</p>)", r'\1<div class="ad">Advertisement · in-article</div>', body, count=1)
    src = ""
    if p.get("src"):
        src = '<div class="src"><h3>Sources</h3><ul>' + "".join(f'<li><a href="{esc(u)}">{esc(t)}</a></li>' for t, u in p["src"]) + "</ul></div>"
    rel = "".join(f'<a href="{esc(r["slug"])}.html"><span class="tag" style="color:var(--red)">{esc(r["cat"])}</span><b>{esc(r["title"])}</b></a>' for r in related)
    ld = json.dumps({"@context": "https://schema.org", "@type": "BlogPosting", "headline": p["title"], "description": p["dek"],
                     "datePublished": date, "author": {"@type": "Organization", "name": "Nirman Diary"}, "mainEntityOfPage": url})
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(p['title'])} | Nirman Diary</title>
<meta name="description" content="{esc(p['dek'])}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{esc(p['title'])}"><meta property="og:description" content="{esc(p['dek'])}"><meta property="og:type" content="article"><meta property="og:url" content="{url}">
<script type="application/ld+json">{ld}</script>
<!-- Paste your AdSense <script> tag here once approved -->
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;700;800&family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<header><div class="w"><a class="logo" href="../index.html">Nirman<b>.</b>Diary</a><nav><a href="../index.html#pulse">Nepal pulse</a><a href="../index.html#today">Today</a><a href="../index.html#careers">Careers</a><a href="../index.html#community">Community</a><a href="../index.html#archive">Library</a></nav></div></header>
<main><div class="phead"><div class="w"><span class="tag">{esc(p['cat'])}</span><h1>{esc(p['title'])}</h1><p>{esc(p['dek'])}</p><span class="meta">Nirman Diary · {datetime.date.fromisoformat(date).strftime('%d %B %Y').lstrip('0')} · {max(1, round(p.get('words', 600) / 200)) if p.get('words') else p.get('read', 5)} min read</span></div></div>
<article class="body">{body}{src}<div class="ad">Advertisement · 336 × 280</div><h2>Keep reading</h2><div class="rel">{rel}</div></article></main>
<footer><div class="w"><span>© 2026 Nirman Diary · <a href="mailto:dairynirman@gmail.com">dairynirman@gmail.com</a></span><span><a href="../index.html#about">About</a> · <a href="../index.html#privacy">Privacy policy</a> · <a href="../index.html#terms">Terms</a> · <a href="../index.html#disclaimer">Disclaimer</a> · <a href="../index.html#contact">Contact</a></span></div></footer>
</body></html>"""


os.makedirs(os.path.join(ROOT, "p"), exist_ok=True)
posts = today + older + library
keep = set()
for p in posts:
    same = [q for q in posts if q is not p and q["cat"] == p["cat"]]
    rel = (same + [q for q in posts if q is not p and q not in same])[:4]
    fn = os.path.join(ROOT, "p", p["slug"] + ".html"); keep.add(fn)
    open(fn, "w", encoding="utf-8").write(page(p, rel))
for f in glob.glob(os.path.join(ROOT, "p", "*.html")):
    if f not in keep: os.remove(f)

urls = [(BASE, latest)] + [(f"{BASE}p/{p['slug']}.html", p.get("date") or "2026-12-12") for p in posts]
urls += [(f"{BASE}summit-2026/", "2026-12-12")]  # standalone dashboard page, not generated
open(os.path.join(ROOT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    "".join(f"  <url><loc>{u}</loc><lastmod>{d}</lastmod></url>\n" for u, d in urls) + "</urlset>\n")
open(os.path.join(ROOT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n")
open(os.path.join(ROOT, ".nojekyll"), "w").write("")
print(f"Built: today={latest} ({len(today)} posts), older daily={len(older)}, library={len(library)}, pages={len(posts)}")
