"""Dependency-free static portfolio checks; not rendered/deployed-site proof."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
import hashlib
import re

ROOT = Path(__file__).resolve().parent
PAGES = sorted(p for p in ROOT.rglob("*.html") if ".git" not in p.parts)

class Page(HTMLParser):
    def __init__(self, allow_counter=False):
        super().__init__()
        self.allow_counter = allow_counter; self.scripts = []
        self.links = []; self.ids = []; self.labels = []; self.h1_count = 0
        self.styles = []; self.resources = []; self.lang = None; self.meta = {}
        self.heading_levels = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        assert tag not in {"iframe", "form", "input", "object", "embed"}, tag
        if tag == "script":
            assert self.allow_counter and a == {"src": "/portfolio-counter.js?v=20261219", "data-counter-site": "simon5530", "defer": None}, a
            self.scripts.append(a)
        assert not any(k.startswith("on") for k in a), "inline handler"
        if tag == "html": self.lang = a.get("lang")
        if tag == "meta": self.meta[a.get("name", "")] = a.get("content", "")
        if tag == "h1": self.h1_count += 1
        if re.fullmatch("h[1-6]", tag): self.heading_levels.append(int(tag[1]))
        if "id" in a: self.ids.append(a["id"])
        if "aria-labelledby" in a: self.labels += a["aria-labelledby"].split()
        for key in ("href", "src"):
            if key in a: self.links.append(a[key])
        if tag == "link" and a.get("rel") == "stylesheet": self.styles.append(a["href"])
        if "src" in a: self.resources.append(a["src"])
        if tag == "img": assert all(k in a for k in ("alt", "width", "height"))

def parse(path):
    page = Page(allow_counter=path in {ROOT/"index.html", ROOT/"en/index.html", ROOT/"rallypaw/index.html", ROOT/"rallypaw/zh-Hant/index.html"}); page.feed(path.read_text()); return page

def local_target(page_path, link):
    u = urlsplit(link)
    if not u.path: target = page_path
    elif u.path.startswith("/"): target = ROOT / unquote(u.path).lstrip("/")
    else: target = page_path.parent / unquote(u.path)
    target = target.resolve()
    assert target.is_relative_to(ROOT), link
    if target.is_dir(): target = target / "index.html"
    return target

for path in PAGES:
    text = path.read_text(); page = parse(path)
    assert len(page.scripts) == (1 if path in {ROOT/"index.html", ROOT/"en/index.html", ROOT/"rallypaw/index.html", ROOT/"rallypaw/zh-Hant/index.html"} else 0), path
    assert page.lang in {"zh-Hant", "en"}, path
    assert page.h1_count == 1, path
    assert len(page.ids) == len(set(page.ids)), path
    assert set(page.labels) <= set(page.ids), (path, page.labels)
    assert "viewport" in page.meta and page.meta.get("description"), path
    assert "<title>" in text and "http-equiv" not in text.lower(), path
    previous = 0
    for level in page.heading_levels:
        assert level <= previous + 1, (path, level)
        previous = level
    for link in page.links:
        u = urlsplit(link)
        assert u.scheme in ("", "https", "mailto"), link
        assert not u.username and not u.password, link
        if u.scheme: continue
        target = local_target(path, link)
        assert target.is_file(), (path, link)
        if u.fragment: assert unquote(u.fragment) in parse(target).ids, (path, link)
    for link in page.styles + page.resources:
        assert not urlsplit(link).scheme and not link.startswith("//"), link
    print("PASS", path.relative_to(ROOT), "structure, local links, anchors, passive resources")

home = (ROOT / "index.html").read_text()
assert 'name="google-site-verification" content="vWptbs9TVGAVD5e8nt0rIMpBAvX0UxbCE4tjinkKYio"' in home
for required in ("/gog/", "/privacy/", "/terms/", "/rallypaw/", "/resume/", "https://github.com/simon5530/applied-agent-systems"):
    assert required in home, required
for path in [ROOT/"index.html", ROOT/"resume/index.html"]:
    t = path.read_text()
    assert set(re.findall(r"[\w.+-]+@[\w.-]+\.[a-zA-Z]{2,}", t)) <= {"simon5530@gmail.com"}, path
    assert "agent-liaison" not in t.lower(), path
    assert '/portfolio.css' in t and 'class="skip"' in t, path
assert 'https://clawhub.ai/steipete/skills/gog' in (ROOT/'gog/index.html').read_text()

css = (ROOT / "portfolio.css").read_text()
defs = dict(re.findall(r"(--[\w-]+)\s*:\s*([^;}]+)", css))
refs = set(re.findall(r"var\((--[\w-]+)", css))
assert refs <= defs.keys(), refs-defs.keys()
def check(k, seen):
    assert k not in seen, ("cycle", k)
    for child in re.findall(r"var\((--[\w-]+)", defs[k]): check(child, seen|{k})
for k in defs: check(k, set())
assert "a:focus-visible" in css and "outline:3px solid" in css
assert "prefers-reduced-motion" in css and "@media print" in css
assert "box-sizing:border-box" in css and "html,body{overflow-x:clip}" in css
assert "100vw" not in css and "transition:all" not in css
assert "@import" not in css and "url(" not in css and "@font-face" not in css
assert "minmax(0,1fr)" in css and "max-width:580px" in css
assert "overflow-wrap:break-word" in css and "--container" in css
print("PASS loaded CSS tokens resolve without cycles; focus, print, reduced-motion and mobile source guards")

# Check actual light/dark text combinations from the screen token block.
screen_defs = dict(re.findall(r"(--[\w-]+)\s*:\s*(#[a-fA-F0-9]{6})", css.split("@media print")[0]))
def lum(h):
    rgb = [int(h[i:i+2],16)/255 for i in (1,3,5)]
    rgb = [v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4 for v in rgb]
    return sum(v*w for v,w in zip(rgb,[.2126,.7152,.0722]))
for fg,bg in [("ink","paper"),("ink-2","paper"),("muted","paper"),("accent","paper"),("accent","sage"),("ink","sage"),("ink-2","sage"),("on-ink","ink"),("on-ink","ink-2"),("muted-on-ink","ink")]:
    x,y = sorted([lum(screen_defs['--color-'+fg]),lum(screen_defs['--color-'+bg])])
    ratio = (y+.05)/(x+.05)
    assert ratio >= 4.5, (fg,bg,ratio)
    print("PASS text contrast",fg,bg,round(ratio,2))

for path in ROOT.rglob("*"):
    if not path.is_file() or ".git" in path.parts: continue
    assert path.suffix.lower() not in {".json", ".pem", ".key", ".p12", ".pdf", ".ppt", ".pptx"}, path
    assert "client_secret_" not in path.name, path
print("PASS public tree contains no credential artifacts, resume PDF or slide archive")

# Locked policy bytes from the clean pre-redesign checkout.
LOCKED = {
    "privacy/index.html": "4c0297ba692cf4f329b21bbaa194f57bc4556ab8088ad019533bb99220efa00a",
    "terms/index.html": "1887335aa887d0a1120ac4e1bf1be28125cbb900bba619c038dee55b4bc40ad2",
    "style.css": "f0cd46a036d626384240c690543f6616f2f32c167065c8b651d9ec13aacf9bbb",
}
for name, expected in LOCKED.items():
    assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest() == expected, name
print("PASS root privacy, terms and their original stylesheet remain byte-for-byte unchanged")
