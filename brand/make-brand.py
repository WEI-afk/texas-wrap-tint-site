#!/usr/bin/env python3
"""Draw the Texas Wrap & Tint logo files into this folder.

Everything is built from numbers in this file, so the mark and the wordmark can
be re-cut by changing a value and running:   python3 -I brand/make-brand.py

The idea: a lone star with film being laid across it. One cut angle runs through
the whole identity, 18 degrees off vertical, which is the angle of a star's own
edge. The film edge on the star and every open stroke end in TEXAS use it.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, "..", "share-src", "font", "satoshi-700.woff2")

VIOLET, MAGENTA, NEON, CYAN = "#420b8b", "#cf03c3", "#fe00c5", "#8ffcf9"
CYAN_DEEP = "#52d6e4"
INK, WHITE = "#04060e", "#ffffff"

CUT = math.radians(18)          # the one angle
TAN = math.tan(CUT)


# ---------------------------------------------------------------- geometry
def star(cx, cy, R, k=0.382, n=5):
    pts = []
    for i in range(n * 2):
        a = math.radians(-90 + i * 180 / n)
        r = R if i % 2 == 0 else R * k
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def clip(poly, nx, ny, c):
    """Keep the part of poly where nx*x + ny*y <= c."""
    out = []
    for i, p in enumerate(poly):
        q = poly[(i + 1) % len(poly)]
        dp, dq = nx * p[0] + ny * p[1] - c, nx * q[0] + ny * q[1] - c
        if dp <= 0:
            out.append(p)
        if (dp < 0 < dq) or (dq < 0 < dp):
            t = dp / (dp - dq)
            out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
    return out


def meet(p1, p2, p3, p4):
    x1, y1, x2, y2, x3, y3, x4, y4 = *p1, *p2, *p3, *p4
    d = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    a, b = x1 * y2 - y1 * x2, x3 * y4 - y3 * x4
    return ((a * (x3 - x4) - (x1 - x2) * b) / d, (a * (y3 - y4) - (y1 - y2) * b) / d)


def d(poly, dx=0.0, dy=0.0, s=1.0):
    if not poly:
        return ""
    return "M" + "L".join("%.2f %.2f" % (dx + x * s, dy + y * s) for x, y in poly) + "Z"


# ---------------------------------------------------------------- the mark
# drawn in a 100 x 100 box
STAR = star(50, 54.775, 50)
NX, NY = math.cos(CUT), math.sin(CUT)           # normal of the film edge, pointing right
EDGE = NX * 56 + NY * 54.775                    # where the film edge sits


GAP = 3.0                                       # the sliver of ground between the two films


def mark_parts():
    film = clip(STAR, NX, NY, EDGE - GAP / 2)    # the wrap film
    other = clip(STAR, -NX, -NY, -(EDGE + GAP / 2))   # the tint film
    return film, other


def mark(dx=0.0, dy=0.0, s=1.0, mode="color", gid="g"):
    """mode: color (for dark grounds), color-light (for light grounds), white, black.
    white and black are true one-colour cuts: two solid pieces, kept apart by a wider gap."""
    if mode in ("white", "black"):
        wide = 5.0
        film = clip(STAR, NX, NY, EDGE - wide / 2)
        other = clip(STAR, -NX, -NY, -(EDGE + wide / 2))
        return '<path fill="%s" d="%s"/>' % (WHITE if mode == "white" else INK, d(film, dx, dy, s) + d(other, dx, dy, s))
    film, other = mark_parts()

    def grad(i, x1, y1, x2, y2, stops):
        return ('<linearGradient id="%s%d" gradientUnits="userSpaceOnUse" x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f">%s</linearGradient>'
                % (gid, i, dx + x1 * s, dy + y1 * s, dx + x2 * s, dy + y2 * s,
                   "".join('<stop offset="%s" stop-color="%s"/>' % st for st in stops)))

    g1 = grad(1, 8, 92, 62, 14, (("0", VIOLET), (".55", MAGENTA), ("1", NEON)))
    if mode == "color":      # the tint film: clear cyan, shading down like a tint strip
        g2 = grad(2, 70, 40, 80, 96, (("0", CYAN), ("1", CYAN_DEEP)))
    else:                    # on a light ground cyan would vanish, so the second film goes violet
        g2 = grad(2, 70, 40, 80, 96, (("0", VIOLET), ("1", "#2a0660")))
    return ('<defs>%s%s</defs><path fill="url(#%s1)" d="%s"/><path fill="url(#%s2)" d="%s"/>'
            % (g1, g2, gid, d(film, dx, dy, s), gid, d(other, dx, dy, s)))


# ---------------------------------------------------------------- TEXAS
# cap height 100, stroke S; open stroke ends are cut at the star angle
S = 23
SL = S * TAN                                    # how far a cut leans across one stroke


def glyph_T():
    w = 118
    a, b = (w - S) / 2, (w + S) / 2
    return w, [[(SL, 0), (w, 0), (w - SL, S), (b, S), (b, 100), (a, 100), (a, S), (0, S)]]


def glyph_E():
    w = 104
    m1, m2 = 50 - S / 2 + 1, 50 + S / 2 - 1     # the middle bar is a touch lighter
    ml = (m2 - m1) * TAN
    return w, [[(0, 0), (w, 0), (w - SL, S), (S, S), (S, m1), (w - 12, m1), (w - 12 - ml, m2), (S, m2),
                (S, 100 - S), (w, 100 - S), (w - SL, 100), (0, 100)]]


def glyph_X():
    w, b = 122, 32
    a1, a2 = ((0, 0), (w - b, 100)), ((b, 0), (w, 100))
    b1, b2 = ((w - b, 0), (0, 100)), ((w, 0), (b, 100))
    return w, [[(0, 0), (b, 0), meet(*a2, *b1), (w - b, 0), (w, 0), meet(*a2, *b2),
                (w, 100), (w - b, 100), meet(*a1, *b2), (b, 100), (0, 100), meet(*a1, *b1)]]


def glyph_A():
    w, top, leg = 126, 34, 32
    k = ((w - top) / 2) / 100                   # lean of a leg, x per y
    bar1, bar2 = 60, 80

    def lx(y):                                   # inner edge of the left leg at height y
        return leg + (100 - y) * k

    apex_y = 100 - (w / 2 - leg) / k
    outer = [(0, 100), ((w - top) / 2, 0), ((w + top) / 2, 0), (w, 100), (w - leg, 100),
             (w - lx(bar2), bar2), (lx(bar2), bar2), (leg, 100)]
    counter = [(lx(bar1), bar1), (w / 2, apex_y), (w - lx(bar1), bar1)]
    return w, [outer, counter]


def glyph_S():
    w, c = 108, 13                               # c: corner cut
    h = S / 2
    mid1, mid2 = 50 - h, 50 + h
    ci = max(c - S * math.tan(math.radians(22.5)) / 1.0 * 0.55, 2)   # inner corners keep a small cut
    return w, [[
        (c, 0), (w, 0), (w - SL, S), (S + ci, S), (S, S + ci), (S, mid1 - ci), (S + ci, mid1),
        (w - c, mid1), (w, mid1 + c), (w, 100 - c), (w - c, 100),
        (0, 100), (SL, 100 - S), (w - S - ci, 100 - S), (w - S, 100 - S - ci), (w - S, mid2 + ci), (w - S - ci, mid2),
        (c, mid2), (0, mid2 - c), (0, c),
    ]]


GAPS = {"TE": 13, "EX": 11, "XA": 4, "AS": 9}


def texas():
    """Returns (width, path data) with cap height 100."""
    x, out, prev = 0.0, "", ""
    for name, fn in zip("TEXAS", (glyph_T, glyph_E, glyph_X, glyph_A, glyph_S)):
        if prev:
            x += GAPS[prev + name]
        w, polys = fn()
        out += "".join(d(p, x) for p in polys)
        x += w
        prev = name
    return x, out


# ---------------------------------------------------------------- WRAP & TINT (Satoshi Bold, outlined)
def tagline(text, cap, width):
    """Outline `text`, cap height `cap`, letters spread to fill `width`. Returns path data from x=0, top y=0."""
    from fontTools.pens.svgPathPen import SVGPathPen
    from fontTools.pens.transformPen import TransformPen
    from fontTools.ttLib import TTFont

    f = TTFont(FONT)
    gs, cmap, hmtx = f.getGlyphSet(), f.getBestCmap(), f["hmtx"]
    s = cap / f["OS/2"].sCapHeight
    names = [cmap[ord(ch)] for ch in text]
    adv = [hmtx[n][0] * s for n in names]
    lsb = hmtx[names[0]][1] * s
    # ink width of the last glyph, so the row ends flush with the wordmark
    from fontTools.pens.boundsPen import BoundsPen
    bp = BoundsPen(gs)
    gs[names[-1]].draw(bp)
    last_ink_right = bp.bounds[2] * s
    natural = sum(adv[:-1]) + last_ink_right - lsb
    track = (width - natural) / (len(text) - 1)
    x, out = -lsb, ""
    for n, a in zip(names, adv):
        pen = SVGPathPen(gs, ntos=lambda v: "%.2f" % v)
        gs[n].draw(TransformPen(pen, (s, 0, 0, -s, x, cap)))
        out += pen.getCommands()
        x += a + track
    return out


# ---------------------------------------------------------------- lockups
def svg(w, h, body, bg=None, title="Texas Wrap &amp; Tint"):
    rect = '<rect width="%.0f" height="%.0f" fill="%s"/>' % (w, h, bg) if bg else ""
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %.0f %.0f" width="%.0f" height="%.0f" role="img" '
            'aria-label="%s"><title>%s</title>%s%s</svg>\n' % (w, h, w, h, title, title, rect, body))


TAG_CAP, TAG_GAP = 26, 18


def words(dx, dy, s, fill, tag_fill=None):
    w, tex = texas()
    tag = tagline("WRAP & TINT", TAG_CAP, w - 2)
    return ('<g transform="translate(%.2f %.2f) scale(%.4f)"><path fill="%s" fill-rule="evenodd" d="%s"/>'
            '<path fill="%s" transform="translate(1 %d)" d="%s"/></g>'
            % (dx, dy, s, fill, tex, tag_fill or fill, 100 + TAG_GAP, tag))


def horizontal(mode="color", bg=None):
    tw, _ = texas()
    th = 100 + TAG_GAP + TAG_CAP
    ms = th / 90.45                              # the star stands exactly as tall as the words
    gap = 30
    W, H = 95.1 * ms + gap + tw, th
    ink = INK if mode in ("color-light", "black") else WHITE
    body = mark(-2.45 * ms, -4.775 * ms, ms, mode) + words(95.1 * ms + gap, 0, 1, ink)
    return svg(W, H, body, bg)


def stacked(mode="color", bg=None):
    tw, _ = texas()
    ms = 3.3
    mh = 90.45 * ms
    gap = 46
    W, H = tw, mh + gap + 100 + TAG_GAP + TAG_CAP
    ink = INK if mode in ("color-light", "black") else WHITE
    body = mark((W - 100 * ms) / 2, -4.775 * ms, ms, mode) + words(0, mh + gap, 1, ink)
    return svg(W, H, body, bg)


def mark_only(mode="color", bg=None, pad=0.0):
    side = 100 + pad * 2
    return svg(side, side, mark(pad, pad, 1, mode), bg, "Texas Wrap &amp; Tint star")


def app_icon():
    """Square tile for a favicon, a social avatar or a phone home screen."""
    return svg(128, 128, '<rect width="128" height="128" rx="28" fill="%s"/>' % INK + mark(19, 17, 0.9, "color"), None,
               "Texas Wrap &amp; Tint star")


def construction():
    """How the star is cut: one line, 18 degrees off vertical, parallel to the star's own edge."""
    film, other = mark_parts()
    ox, oy, sc = 60, 30, 3.0
    def P(x, y):
        return ox + x * sc, oy + y * sc
    # the cut line, run past the star
    px, py = 56, 54.775
    ux, uy = math.sin(CUT), -math.cos(CUT)
    a, b = P(px + ux * 62, py + uy * 62), P(px - ux * 80, py - uy * 80)
    foot = b
    vtop = (foot[0], foot[1] - 92)
    r = 64
    arc_end = (foot[0] + r * math.sin(CUT), foot[1] - r * math.cos(CUT))
    # the star edge the cut is parallel to: top point to lower-left point
    e1, e2 = P(*STAR[0]), P(*STAR[6])
    line = 'stroke="#8ffcf9" stroke-width="1.5" fill="none"'
    dim = 'stroke="rgba(255,255,255,.38)" stroke-width="1.2" fill="none" stroke-dasharray="5 6"'
    body = (
        '<path d="%s" fill="none" stroke="rgba(255,255,255,.5)" stroke-width="1.5"/>' % d(STAR, ox, oy, sc)
        + '<path d="%s" fill="%s" fill-opacity=".5"/><path d="%s" fill="%s" fill-opacity=".42"/>'
        % (d(film, ox, oy, sc), MAGENTA, d(other, ox, oy, sc), CYAN)
        + '<path d="M%.1f %.1fL%.1f %.1f" %s/>' % (e1[0], e1[1] - 0, e2[0], e2[1], dim)
        + '<path d="M%.1f %.1fL%.1f %.1f" %s/>' % (*a, *b, line)
        + '<path d="M%.1f %.1fL%.1f %.1f" %s/>' % (*foot, *vtop, dim)
        + '<path d="M%.1f %.1fA%d %d 0 0 1 %.1f %.1f" %s/>' % (foot[0], foot[1] - r, r, r, *arc_end, line)
        + '<text x="%.1f" y="%.1f" fill="#8ffcf9" font-family="Satoshi,system-ui,sans-serif" font-weight="700" font-size="22">18\u00b0</text>'
        % (foot[0] + 30, foot[1] - r + 26)
    )
    return svg(420, 450, body, None, "How the star is cut")


def pngs():
    """Raster copies for places that cannot take SVG. Uses sips, which ships with macOS."""
    import subprocess
    out = os.path.join(HERE, "png")
    os.makedirs(out, exist_ok=True)
    jobs = [("logo-horizontal.svg", "logo-horizontal-2000.png", 2000), ("logo-horizontal-on-light.svg", "logo-horizontal-on-light-2000.png", 2000),
            ("logo-horizontal-white.svg", "logo-horizontal-white-2000.png", 2000), ("logo-horizontal-black.svg", "logo-horizontal-black-2000.png", 2000),
            ("logo-stacked.svg", "logo-stacked-1600.png", 1600), ("logo-stacked-on-light.svg", "logo-stacked-on-light-1600.png", 1600),
            ("star.svg", "star-1024.png", 1024), ("icon.svg", "icon-512.png", 512), ("icon.svg", "icon-180.png", 180), ("icon.svg", "icon-32.png", 32)]
    for src, dst, size in jobs:
        subprocess.run(["sips", "-s", "format", "png", "-Z", str(size), os.path.join(HERE, src), "--out", os.path.join(out, dst)],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print("png/" + dst)


FILES = {
    "logo-horizontal.svg": lambda: horizontal("color"),
    "logo-horizontal-on-light.svg": lambda: horizontal("color-light"),
    "logo-horizontal-white.svg": lambda: horizontal("white"),
    "logo-horizontal-black.svg": lambda: horizontal("black"),
    "logo-stacked.svg": lambda: stacked("color"),
    "logo-stacked-on-light.svg": lambda: stacked("color-light"),
    "logo-stacked-white.svg": lambda: stacked("white"),
    "logo-stacked-black.svg": lambda: stacked("black"),
    "star.svg": lambda: mark_only("color"),
    "star-on-light.svg": lambda: mark_only("color-light"),
    "star-white.svg": lambda: mark_only("white"),
    "star-black.svg": lambda: mark_only("black"),
    "icon.svg": app_icon,
    "construction.svg": construction,
}

if __name__ == "__main__":
    for name, fn in FILES.items():
        open(os.path.join(HERE, name), "w", encoding="utf-8").write(fn())
        print(name)
    if "--no-png" not in sys.argv:
        pngs()
