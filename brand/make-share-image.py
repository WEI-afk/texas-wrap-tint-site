#!/usr/bin/env python3
"""Draw the link-preview picture (Open Graph / Twitter card) into brand/png/.

1200 x 630, the size Facebook, LinkedIn, iMessage and X expect. It is the
horizontal logo on the site's dark background with a thin film-colored rule.
Run after make-brand.py:   python3 -I brand/make-share-image.py
"""
import os

from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1200, 630
BG = (4, 6, 14)

im = Image.new("RGB", (W, H), BG)
logo = Image.open(os.path.join(HERE, "png", "logo-horizontal-2000.png")).convert("RGBA")
lw = 860
logo = logo.resize((lw, round(logo.height * lw / logo.width)), Image.LANCZOS)
im.paste(logo, ((W - lw) // 2, (H - logo.height) // 2 - 10), logo)

# film rule along the bottom: violet to magenta to tint, the star's colors
d = ImageDraw.Draw(im)
stops = [(0, (66, 11, 139)), (0.5, (207, 3, 195)), (1, (143, 252, 249))]
for x in range(W):
    t = x / (W - 1)
    for (a, ca), (b, cb) in zip(stops, stops[1:]):
        if a <= t <= b:
            k = (t - a) / (b - a)
            c = tuple(round(ca[i] + (cb[i] - ca[i]) * k) for i in range(3))
            break
    d.line([(x, H - 10), (x, H)], fill=c)

out = os.path.join(HERE, "png", "share-1200x630.png")
im.save(out, optimize=True)
print("png/share-1200x630.png %.0f KB" % (os.path.getsize(out) / 1024))
