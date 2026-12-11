"""Draw the share image of every built page that asks for one.

usage: og_images.py SITE_DIR OUT_DIR

A page asks by naming https://fmeira.dev/assets/og/<name>.png in og:image; the
picture is its og:title on the site's grid paper, written to OUT_DIR/<name>.png.
Needs Chrome: $CHROME, or google-chrome on the path.
"""
import html, os, pathlib, re, struct, subprocess, sys, tempfile

PREFIX = "https://fmeira.dev/assets/og/"
W, H = 1200, 630

TEMPLATE = """<!DOCTYPE html><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;700&family=Archivo+Black&family=IBM+Plex+Mono&display=block" rel="stylesheet">
<style>
* { box-sizing: border-box; margin: 0; }
body { width: 1200px; height: 630px; overflow: hidden; padding: 64px 72px; color: #1a1d1f;
  display: flex; flex-direction: column; font-family: Archivo, sans-serif; background-color: #f5f6f4;
  background-image: linear-gradient(rgba(26,29,31,.05) 1px, transparent 1px), linear-gradient(90deg, rgba(26,29,31,.05) 1px, transparent 1px);
  background-size: 30px 30px; }
.top { display: flex; justify-content: space-between; align-items: center; font-size: 28px; font-weight: 700; }
.mono { font-family: "IBM Plex Mono", monospace; font-size: 22px; font-weight: 400; color: #c03d17; }
.mid { margin: auto 0; }
h1 { font-family: "Archivo Black", sans-serif; font-weight: 400; line-height: 1.04; letter-spacing: -.02em; text-wrap: balance; }
.dim { position: relative; height: 1px; background: #c03d17; width: 560px; margin: 30px 0 26px; }
.dim::before, .dim::after { content: ""; position: absolute; top: -7px; width: 1px; height: 15px; background: #c03d17; }
.dim::after { right: 0; }
p { font-size: 40px; line-height: 1.3; font-weight: 500; color: #5d6461; max-width: 24em; text-wrap: balance; }
</style>
<div class="top"><span>Flávio Meira</span><span class="mono">fmeira.dev</span></div>
<div class="mid"><h1 style="font-size:@@size@@px">@@head@@</h1><div class="dim"></div><p>@@sub@@</p></div>"""


def meta(page, prop):
    m = re.search(r'<meta property="%s" content="([^"]*)"' % prop, page)
    return html.unescape(m.group(1)) if m else ""


def main(site, out):
    chrome = os.environ.get("CHROME", "google-chrome")
    os.makedirs(out, exist_ok=True)
    done = 0
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        for f in sorted(pathlib.Path(site).rglob("*.html")):
            page = f.read_text(encoding="utf-8")
            image = meta(page, "og:image")
            if not image.startswith(PREFIX):
                continue
            # "Claude sem complicação: o básico..." and "Blog — Flávio Meira"
            # break into a headline and a line under it.
            head, sub = (re.split(r": | — ", meta(page, "og:title"), maxsplit=1) + [""])[:2]
            size = 116 if len(head) <= 16 else 92 if len(head) <= 30 else 72
            src = pathlib.Path(tmp, "page.html")
            src.write_text(
                TEMPLATE.replace("@@size@@", str(size)).replace("@@head@@", html.escape(head))
                .replace("@@sub@@", html.escape(sub[:1].upper() + sub[1:])), encoding="utf-8")
            png = pathlib.Path(out, image[len(PREFIX):]).resolve()
            subprocess.run(
                [chrome, "--headless=new", "--disable-gpu", "--no-sandbox", "--hide-scrollbars",
                 "--force-device-scale-factor=1", f"--window-size={W},{H}", "--virtual-time-budget=10000",
                 f"--user-data-dir={tmp}/profile", f"--screenshot={png}", src.as_uri()],
                check=True, timeout=120, stderr=subprocess.DEVNULL)
            got = struct.unpack(">II", png.read_bytes()[16:24])
            if got != (W, H):
                sys.exit(f"{png.name}: {got}, expected {W}x{H}")
            done += 1
    print(f"{done} share images")
    if not done:
        sys.exit("no page names a share image")


if __name__ == "__main__":
    main(*sys.argv[1:])
