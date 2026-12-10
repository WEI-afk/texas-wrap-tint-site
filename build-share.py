#!/usr/bin/env python3
"""Build the shareable copy of the page into ./share/.

The hosted page may not load remote images or remote font stylesheets, so this
script takes the files downloaded into ./share-src/, shrinks them into
./share/img and ./share/font, and writes ./share/index.html with every remote
address swapped for a local one. It also adds the fixed "design preview" strip
and turns the quote form into a notice, because a hosted preview cannot send.

Run from the project folder:  python3 -I build-share.py
Add --html-only to rebuild only index.html after editing ../index.html.
"""
import os
import re
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "share-src")
OUT = os.path.join(HERE, "share")
REMOTE = "https://rodeowerkz.com/wp-content/uploads/"

# remote path -> (local name, kind)
#   photo : opaque picture, resized to `w` wide, lossy WebP
#   alpha : picture with transparency, resized to `w` wide, lossy WebP with alpha
#   layer : flat film shape, resized to `w` wide, lossless WebP (only its outline matters)
ASSETS = {
    "2026/05/DSC05379-1.jpg": ("hero.webp", "photo", 2000),
    "2026/10/DSC02310-2.jpg": ("amg.webp", "photo", 1600),
    "2026/11/DSC02195-1.jpg": ("green-911.webp", "photo", 1600),
    "2026/07/DSC00681_1MB.jpg": ("white-911.webp", "photo", 1100),
    "2025/09/a0ab65_f0ddb4884fe44116826cee6fbd165a85mv2-1.webp": ("ram.webp", "photo", 1100),
    "2025/09/1-8-1.webp": ("martini.webp", "photo", 1000),
    "2025/09/2-10-1.webp": ("bentley.webp", "photo", 1000),
    "2025/09/2023-02-22.webp": ("orange.webp", "photo", 680),
    "2025/09/Untitled-1-scaled.jpg": ("ppf.webp", "photo", 1400),
    "2025/10/Color-PPF-2.jpg": ("color-ppf.webp", "photo", 800),
    "2025/09/Full-Wrap-1.jpg": ("fleet.webp", "photo", 1000),
    "2025/10/Supreme-Package-Cover.jpg": ("tint.webp", "photo", 1000),
    "2025/09/Car-Base.png": ("car.webp", "alpha", 1600),
    "2025/09/Front-Bumper.png": ("l-bumper.webp", "layer", 1600),
    "2025/09/Hood.png": ("l-hood.webp", "layer", 1600),
    "2025/09/Front-Left-Panel.png": ("l-fender-far.webp", "layer", 1600),
    "2025/09/Front-Right-Side-Panel.png": ("l-fender-near.webp", "layer", 1600),
    "2025/09/Mirrors.png": ("l-mirrors.webp", "layer", 1600),
    "2025/09/Top-Roof.png": ("l-roof.webp", "layer", 1600),
    "2025/09/Doors.png": ("l-doors.webp", "layer", 1600),
    "2025/09/Bottom-Car-Panel.png": ("l-rear.webp", "layer", 1600),
    "2025/09/Rear-Bumper.png": ("l-rear-bumper.webp", "layer", 1600),
}

FONT_CSS = "".join(
    "@font-face{font-family:Satoshi;src:url(font/satoshi-%d.woff2) format('woff2');font-weight:%d;font-style:normal;font-display:swap}\n" % (w, w)
    for w in (400, 500, 700)
)

STRIP_CSS = """
/* ---------- shared copy only: the design-preview strip ---------- */
.pvbar{position:fixed;inset:auto 0 0 0;z-index:80;height:32px;display:flex;align-items:center;justify-content:center;padding:0 12px;background:#fff;color:#04060e;font:700 12px/1 Satoshi,system-ui,sans-serif;letter-spacing:.02em;white-space:nowrap}
.pvbar a{text-decoration:underline;text-underline-offset:2px}
.pvbar .w{display:none}
@media (min-width:600px){.pvbar .w{display:inline}}
body{padding-bottom:32px}
.film{height:calc(100vh - 32px);height:calc(100svh - 32px)}
.form .sent{margin-top:16px;padding:14px 16px;border-radius:8px;background:rgba(143,252,249,.1);border:1px solid rgba(143,252,249,.35);font-size:15px;line-height:1.5;color:#fff}
.form .sent[hidden]{display:none}
"""

STRIP_HTML = (
    '<div class="pvbar" role="note"><span>Design preview · not an official website'
    '<span class="w"> · photos and contact details from <a href="https://rodeowerkz.com/">rodeowerkz.com</a></span></span></div>\n'
)

# the logo files the page uses, copied as they are from ./brand/
BRAND = ("logo-horizontal.svg", "star.svg", "icon.svg", "png/icon-32.png", "png/icon-180.png", "png/icon-512.png", "png/share-1200x630.png")

# the real domain is not chosen yet: index.html uses SITE_URL, the preview uses its own address
SITE_URL = "https://www.example.com/"
PREVIEW_URL = "https://www.benweidesign.com/texas-wrap-tint-site/"

SEARCH = (
    '<meta name="claude:search" content="A design preview of a one-page website for an auto protection and '
    "restyling shop: paint protection film, vinyl wraps, window tint and ceramic coating. Visitors scroll a dark page, "
    "pick a film package to see which panels of a car it covers, hover hotspots on the car, and browse services with "
    'starting prices, a gallery, reviews, questions and blog links. It is marked as a preview, not the official site.">'
)


def build_images():
    from PIL import Image

    os.makedirs(os.path.join(OUT, "img"), exist_ok=True)
    os.makedirs(os.path.join(OUT, "font"), exist_ok=True)
    for remote, (name, kind, width) in ASSETS.items():
        src = os.path.join(SRC, "img", os.path.basename(remote))
        dst = os.path.join(OUT, "img", name)
        im = Image.open(src)
        if im.width > width:
            im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
        if kind == "photo":
            im.convert("RGB").save(dst, "WEBP", quality=80, method=6)
        elif kind == "alpha":
            im.convert("RGBA").save(dst, "WEBP", quality=86, method=6)
        elif kind == "layer":
            im.convert("RGBA").save(dst, "WEBP", lossless=True, method=6)
        print("%-22s %5d x %-5d %6.0f KB" % (name, im.width, im.height, os.path.getsize(dst) / 1024))
    for w in (400, 500, 700):
        shutil.copyfile(os.path.join(SRC, "font", "satoshi-%d.woff2" % w), os.path.join(OUT, "font", "satoshi-%d.woff2" % w))


def build_brand():
    for name in BRAND:
        dst = os.path.join(OUT, "brand", name)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copyfile(os.path.join(HERE, "brand", name), dst)


def build_html():
    s = open(os.path.join(HERE, "index.html"), encoding="utf-8").read()

    # local pictures
    for remote, (name, _kind, _w) in ASSETS.items():
        s = s.replace(REMOTE + remote, "img/" + name)
    left = sorted(set(re.findall(r'(?:src|href)="(https?://[^"]+\.(?:png|jpe?g|webp|svg|gif|woff2?))"', s)))
    if left:
        sys.exit("remote files still referenced: %s" % left)

    # absolute addresses for link previews and structured data point at the hosted preview
    assert SITE_URL in s, "SITE_URL placeholder not found"
    s = s.replace(SITE_URL, PREVIEW_URL)

    # local font, no remote stylesheet
    s = re.sub(r'<link rel="preconnect"[^>]*>\n', "", s)
    s, n = re.subn(r'<link href="https://api\.fontshare\.com[^>]*>\n', "<style>\n" + FONT_CSS + "</style>\n", s)
    assert n == 1, "font stylesheet link not found"

    # title, search description
    s, n = re.subn(r"<title>.*?</title>", "<title>Texas Wrap &amp; Tint · Design Preview</title>\n" + SEARCH, s, count=1, flags=re.S)
    assert n == 1

    # the strip and its styles
    s, n = re.subn(r"</style>\n<script>document\.documentElement", STRIP_CSS + "</style>\n<script>document.documentElement", s, count=1)
    assert n == 1, "main style block not found"
    s, n = re.subn(r"<body>\n", "<body>\n" + STRIP_HTML, s, count=1)
    assert n == 1

    # the quote form cannot send from a hosted preview: show how to reach the shop instead
    s, n = re.subn(r' action="mailto:info@rodeowerkz\.com" method="post" enctype="text/plain"', "", s)
    assert n == 1, "form tag changed"
    s, n = re.subn(
        r'<p class="alt">.*?</p>',
        '<p class="sent" id="sent" role="status" hidden>This is a design preview, so nothing was sent. To get a quote, call '
        "<b>(945) 251-8681</b>, write to <b>info@rodeowerkz.com</b>, or use the "
        '<a href="https://rodeowerkz.com/request-a-quote-form/" style="text-decoration:underline">online quote form</a>.</p>\n'
        '      <p class="alt">Design preview: this form does not send. Phone (945) 251-8681 · info@rodeowerkz.com</p>',
        s,
        count=1,
        flags=re.S,
    )
    assert n == 1, "form note not found"
    s, n = re.subn(
        r"var f=new FormData\(form\), lines=\[\];.*?encodeURIComponent\(lines\.join\('\\n'\)\);",
        "document.getElementById('sent').hidden=false;",
        s,
        count=1,
        flags=re.S,
    )
    assert n == 1, "form script changed"

    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(s)
    print("index.html %6.0f KB" % (os.path.getsize(os.path.join(OUT, "index.html")) / 1024))


if __name__ == "__main__":
    if "--html-only" not in sys.argv:
        build_images()
    build_brand()
    build_html()
