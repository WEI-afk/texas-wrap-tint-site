#!/usr/bin/env python3
"""Build the shareable copy of the page into ./share/.

The hosted page may not load remote font stylesheets, so this script copies the
font files from ./share-src/font and the drawn pictures from ./img into ./share,
and writes ./share/index.html with the font stylesheet swapped for a local one.
It also adds the fixed "design preview" strip and turns the quote form into a
notice, because a hosted preview cannot send.

Run from the project folder:  python3 -I build-share.py
Add --html-only to rebuild only index.html after editing ../index.html.
"""
import glob
import os
import re
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "share-src")
OUT = os.path.join(HERE, "share")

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
    '<span class="w"> · pictures, reviews and contact details are placeholders</span></span></div>\n'
)

# the logo files the page uses, copied as they are from ./brand/
BRAND = ("logo-horizontal.svg", "star.svg", "icon.svg", "png/icon-180.png")

SEARCH = (
    '<meta name="claude:search" content="A design preview of a one-page website for an auto protection and '
    "restyling shop: paint protection film, vinyl wraps, window tint and ceramic coating. Visitors scroll a dark page, "
    "pick a film package to see which panels of a car it covers, hover hotspots on the car, and browse services with "
    'starting prices, a gallery, reviews, questions and blog links. It is marked as a preview, not the official site.">'
)


def build_images():
    out = os.path.join(OUT, "img")
    if os.path.isdir(out):
        shutil.rmtree(out)
    os.makedirs(out)
    os.makedirs(os.path.join(OUT, "font"), exist_ok=True)
    for src in sorted(glob.glob(os.path.join(HERE, "img", "*.svg"))):
        shutil.copyfile(src, os.path.join(out, os.path.basename(src)))
        print("%-24s %6.1f KB" % (os.path.basename(src), os.path.getsize(src) / 1024))
    for w in (400, 500, 700):
        shutil.copyfile(os.path.join(SRC, "font", "satoshi-%d.woff2" % w), os.path.join(OUT, "font", "satoshi-%d.woff2" % w))


def build_brand():
    for name in BRAND:
        dst = os.path.join(OUT, "brand", name)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copyfile(os.path.join(HERE, "brand", name), dst)


def build_html():
    s = open(os.path.join(HERE, "index.html"), encoding="utf-8").read()

    # every picture must be local
    left = sorted(set(re.findall(r'(?:src|href)="(https?://[^"]+\.(?:png|jpe?g|webp|svg|gif|woff2?))"', s)))
    if left:
        sys.exit("remote files still referenced: %s" % left)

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
    s, n = re.subn(r' action="mailto:[^"]+" method="post" enctype="text/plain"', "", s)
    assert n == 1, "form tag changed"
    s, n = re.subn(
        r'<p class="alt">.*?</p>',
        '<p class="sent" id="sent" role="status" hidden>This is a design preview, so nothing was sent.</p>\n'
        '      <p class="alt">Design preview: this form does not send.</p>',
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
