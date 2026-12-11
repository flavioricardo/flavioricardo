"""Check the built site's search and share metadata. usage: check_seo.py SITE_DIR"""
import json, pathlib, re, struct, sys
from html import unescape
from html.parser import HTMLParser

SITE = "https://fmeira.dev"
root = pathlib.Path(sys.argv[1])
bad = []


def need(ok, msg):
    if not ok:
        bad.append(msg)


class Page(HTMLParser):
    """Tags inside <main>, and the text a reader without JavaScript gets."""

    VOID = {"br", "img", "hr", "input", "meta", "link"}

    def __init__(self, html):
        super().__init__()
        self.stack, self.tags, self.text, self.empty = [], [], [], []
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        if "main" in (t for t, _ in self.stack):
            self.tags.append(tag)
        if tag not in self.VOID:
            self.stack.append((tag, len(self.text)))

    def handle_endtag(self, tag):
        if tag not in (t for t, _ in self.stack):  # <img /> closes nothing
            return
        while self.stack:
            t, start = self.stack.pop()
            if t == tag:
                break
        if tag in ("h1", "h2", "h3", "p", "li", "a", "title") and not "".join(self.text[start:]).strip():
            self.empty.append(tag)

    def handle_data(self, data):
        if not {"script", "style"} & {t for t, _ in self.stack}:
            self.text.append(data)


def types(node):
    """Every @type in a JSON-LD tree."""
    if isinstance(node, list):
        return {t for n in node for t in types(n)}
    if isinstance(node, dict):
        return {node.get("@type")} - {None} | {t for v in node.values() for t in types(v)}
    return set()


def load(url):
    f = root / url.strip("/") / "index.html"
    html = f.read_text(encoding="utf-8")
    page = Page(html)
    get = lambda pattern: [unescape(m) for m in re.findall(pattern, html)]
    need(page.tags.count("h1") == 1, f"{url}: {page.tags.count('h1')} h1")
    need(get(r'rel="canonical" href="([^"]*)"') == [SITE + url], f"{url}: canonical")
    need(get(r'property="og:url" content="([^"]*)"') == [SITE + url], f"{url}: og:url")
    need(len(get(r"<title>([^<]+)</title>")) == 1, f"{url}: title")
    desc = get(r'name="description" content="([^"]*)"')
    need(len(desc) == 1 and desc[0].strip(), f"{url}: description {desc}")
    need("noindex" not in html, f"{url}: noindex")
    image = get(r'property="og:image" content="([^"]*)"')
    need(len(image) == 1 and image[0].startswith(SITE + "/"), f"{url}: og:image {image}")
    for i in image:
        png = root / i[len(SITE) + 1:]
        need(png.is_file() and struct.unpack(">II", png.read_bytes()[16:24]) == (1200, 630), f"{url}: {i}")
    found = set()
    for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S):
        try:
            found |= types(json.loads(block))
        except ValueError as e:
            bad.append(f"{url}: JSON-LD {e}")
    return html, page, found


home = {}
for url in ("/", "/pt/"):
    html, page, found = home[url] = load(url)
    need({"WebSite", "ProfilePage", "Person", "Organization"} <= found, f"{url}: JSON-LD {found}")
    need('"@id":"https://fmeira.dev/#author","name"' in html, f"{url}: #author not defined")
    need(not page.empty, f"{url}: empty {page.empty}")
    words = len(" ".join(page.text).split())
    need(words > 700, f"{url}: {words} words without JavaScript")
    for lang, href in (("en", "/"), ("pt-BR", "/pt/"), ("x-default", "/")):
        need(f'hreflang="{lang}" href="{SITE}{href}"' in html, f"{url}: hreflang {lang}")
need('<html lang="en"' in home["/"][0] and '<html lang="pt-BR"' in home["/pt/"][0], "home: html lang")
need("Produtos usados por milhões" in home["/pt/"][0] and "Products used by millions" in home["/"][0], "home: text")
need(home["/"][1].tags == home["/pt/"][1].tags, "home: en.yml and pt.yml build different pages")

indexes = ["/blog/", "/en/blog/"]
posts = ["/" + p.parent.relative_to(root).as_posix() + "/" for b in indexes for p in (root / b.strip("/")).glob("*/index.html")]
for url in indexes:
    _, _, found = load(url)
    need({"Blog", "BlogPosting"} <= found, f"{url}: JSON-LD {found}")
for url in posts:
    html, _, found = load(url)
    need({"BlogPosting", "BreadcrumbList"} <= found, f"{url}: JSON-LD {found}")
    more = re.search(r'<nav class="more".*?</nav>', html, re.S)
    links = re.findall(r'href="([^"]*)"', more.group(0)) if more else []
    folder = url[: url.index("blog/") + 5]
    need(links and url not in links and all(l.startswith(folder) for l in links), f"{url}: related posts {links}")

sitemap = (root / "sitemap.xml").read_text(encoding="utf-8")
llms = (root / "llms.txt").read_text(encoding="utf-8")
for url in ["/", "/pt/", *indexes, *posts]:
    need(f"<loc>{SITE}{url}</loc>" in sitemap, f"{url}: not in sitemap")
    need(f"({SITE}{url})" in llms, f"{url}: not in llms.txt")
need("{{" not in llms and "{%" not in llms, "llms.txt: raw Liquid")
for f in ("favicon.svg", "favicon.ico", "apple-touch-icon.png", "robots.txt"):
    need((root / f).is_file(), f"missing {f}")
need(not (root / "scripts").exists(), "scripts/ published")

if bad:
    sys.exit("\n".join(bad))
print(f"{len(home) + len(indexes) + len(posts)} pages ok")
