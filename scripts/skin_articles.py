"""Gives the daily blog-bot posts (articles/) and the author page the same header, footer and look as the rest of the site.
Runs in the deploy workflow after build.py, on the finished _site folder. Safe to run again: pages already done are skipped.
The look itself is in static/assets/style.css and static/assets/articles.css inside source.zip."""
import pathlib, re, sys

site = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "_site")
about = (site / "about" / "index.html").read_text(encoding="utf-8")
pick = lambda pattern: re.search(pattern, about, re.S).group(0)
css = pick(r'<link rel="stylesheet" href="/assets/style\.css\?v=[^"]+">')
js = pick(r'<script src="/assets/app\.js\?v=[^"]+" defer></script>')
header = pick(r'<header class="site-header">.*?</header>').replace(' aria-current="page"', "")
footer = pick(r'<footer class="site-footer">.*?</footer>')
ver = re.search(r"\?v=([^\"]+)", css).group(1)
done = 0
for p in [*site.glob("articles/*.html"), *site.glob("author/**/*.html")]:
    s = p.read_text(encoding="utf-8")
    if "articles.css" in s or "</head>" not in s or "<body" not in s:
        continue
    at = s.find("<style")                       # site styles first, then the post's own, then articles.css on top
    at = at if 0 <= at < s.find("</head>") else s.find("</head>")
    s = s[:at] + css + "\n" + s[at:]
    s = s.replace("</head>", f'<link rel="stylesheet" href="/assets/articles.css?v={ver}">\n</head>', 1)
    s = re.sub(r"(<body[^>]*>)", lambda m: m.group(1) + "\n" + header, s, count=1)
    i = s.rfind("</body>")
    s = s[:i] + footer + "\n" + js + "\n" + s[i:]
    p.write_text(s, encoding="utf-8")
    done += 1
print("posts and author pages given the site look:", done)
