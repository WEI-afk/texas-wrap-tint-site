#!/usr/bin/env python3
"""Draw every picture the page uses into ./img/ as SVG.

These are placeholders, made here so the site uses no borrowed photos:
  car.svg            the car in the PPF coverage section (transparent, 2048 x 723)
  panel-*.svg        one film shape per panel, drawn over car.svg
  hero.svg ...       studio-style scenes that stand in for shop photos

Swap any scene for a real photo of the same proportions when the shop has one;
the page only needs the file name changed.

Run from the project folder:  python3 -I img/make-img.py
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------- vehicles
# Every vehicle is drawn side-on, nose to the left, in a 2048 wide box with the
# ground at y=700.

COUPE = dict(
    sill_y=632,
    body=(
        "M60 600C40 590 34 560 38 530C42 495 62 470 112 456L330 420"
        "C520 390 680 372 772 362C862 300 950 222 1042 190C1122 165 1262 160 1342 172"
        "C1522 205 1722 300 1862 368L1950 386C1990 394 2010 420 2012 452L2010 590"
        "C2008 615 1990 628 1960 630L1719 632A140 140 0 0 0 1461 632L609 632"
        "A140 140 0 0 0 351 632L132 632C92 630 66 618 60 600Z"
    ),
    glass=(
        "M812 372C888 304 962 238 1052 210C1132 190 1252 188 1324 198"
        "C1452 220 1582 288 1662 348L1622 362L838 380Z"
    ),
    pillars=["M1318 196L1300 372"],
    seams=["M824 380C834 450 840 540 842 626", "M1318 372C1316 450 1310 540 1300 630"],
    wheels=[(480, 578), (1590, 578)],
    tire=122,
    rim=86,
    lights=dict(head="M96 470C140 452 210 442 262 440C250 458 196 476 120 486Z",
                tail="M1938 392L2008 412L2010 434L1940 418Z"),
    mirror="M780 380C774 340 800 318 856 322C884 326 890 356 868 376Z",
    handle="M1214 440h56",
    belt="M330 430C600 400 800 386 1060 386C1380 386 1700 380 1930 404",
    sill="M609 612L1461 612",
)

SUV = dict(
    sill_y=640,
    body=(
        "M56 610C36 590 34 520 46 470C56 440 92 424 150 414L600 372"
        "C680 300 760 226 880 196L1660 186C1780 188 1880 236 1950 300"
        "C1994 340 2012 380 2012 430L2010 600C2006 626 1990 640 1960 640"
        "L1756 640A152 152 0 0 0 1484 640L626 640A152 152 0 0 0 354 640"
        "L126 640C92 640 68 628 56 610Z"
    ),
    glass=("M640 380C710 318 780 254 890 222L1650 212C1760 216 1850 266 1906 330"
           "L1890 352L660 392Z"),
    pillars=["M1150 218L1146 386", "M1530 214L1540 368"],
    seams=["M650 392C660 470 664 560 662 632", "M1150 386C1150 470 1148 560 1146 632",
           "M1540 368C1546 450 1550 540 1550 632"],
    wheels=[(490, 576), (1620, 576)],
    tire=134,
    rim=96,
    lights=dict(head="M70 452C120 436 200 426 270 420C262 440 200 456 90 470Z",
                tail="M1960 330L2008 372L2010 420L1966 392Z"),
    mirror="M610 392C604 362 626 346 670 350C690 352 694 376 678 390Z",
    handle="M1030 450h60",
    belt="M150 430C600 404 1200 396 1960 380",
    sill="M626 616L1484 616",
)

TRUCK = dict(
    sill_y=642,
    body=(
        "M50 612C34 590 32 500 44 440C52 410 84 396 140 392L600 380"
        "C660 300 720 236 800 206L1180 200C1210 200 1222 214 1224 240L1226 380"
        "L2000 380C2010 380 2014 388 2014 400L2012 610C2010 630 1996 642 1970 642"
        "L1780 642A160 160 0 0 0 1494 642L640 642A160 160 0 0 0 354 642"
        "L118 642C86 642 62 630 50 612Z"
    ),
    glass="M626 384C680 314 736 252 810 230L1180 226L1188 384Z",
    pillars=["M930 228L926 384"],
    seams=["M640 384C650 470 652 560 650 632", "M930 384C930 470 930 560 928 632",
           "M1196 384L1196 632", "M1240 384L1240 632"],
    wheels=[(497, 578), (1637, 578)],
    tire=142,
    rim=98,
    lights=dict(head="M56 420C100 406 160 400 210 398L206 432C150 438 96 444 60 450Z",
                tail="M1990 392L2012 392L2012 470L1990 470Z"),
    mirror="M600 396C592 362 614 344 660 348C680 350 686 376 670 392Z",
    handle="M780 450h56",
    belt="M140 400L1226 392",
    sill="M640 620L1494 620",
)

VAN = dict(
    sill_y=640,
    body=(
        "M52 612C36 590 34 520 42 470C50 430 82 412 140 404L420 384"
        "C520 300 600 210 700 150C730 132 760 126 800 126L1940 126C1990 126 2012 150 2012 200"
        "L2012 604C2010 628 1994 640 1966 640L1770 640A148 148 0 0 0 1508 640"
        "L606 640A148 148 0 0 0 344 640L118 640C86 640 64 628 52 612Z"
    ),
    glass="M450 390C540 312 610 236 700 182L760 176L770 392Z",
    pillars=[],
    seams=["M790 392C798 470 800 560 798 632", "M1880 140L1880 632"],
    wheels=[(475, 576), (1639, 576)],
    tire=128,
    rim=88,
    lights=dict(head="M60 452C100 436 170 426 230 422C224 442 170 458 80 470Z",
                tail="M1996 180L2012 180L2012 360L1996 360Z"),
    mirror="M420 398C412 366 436 350 480 354C500 356 504 382 488 396Z",
    handle="M720 450h50",
    belt="M140 416C400 402 600 398 2012 398",
    sill="M606 616L1508 616",
)

KINDS = dict(coupe=COUPE, suv=SUV, truck=TRUCK, van=VAN)


def shade(hex_, f):
    """Lighten (f > 0) or darken (f < 0) a #rrggbb colour."""
    r, g, b = (int(hex_[i:i + 2], 16) for i in (1, 3, 5))
    if f >= 0:
        r, g, b = (round(c + (255 - c) * f) for c in (r, g, b))
    else:
        r, g, b = (round(c * (1 + f)) for c in (r, g, b))
    return "#%02x%02x%02x" % (r, g, b)


def wheel(uid, cx, cy, tire, rim, caliper=None):
    spokes = "".join(
        '<rect x="%g" y="%g" width="%g" height="%g" rx="%g" transform="rotate(%d %g %g)" fill="url(#%s-rim)"/>'
        % (cx - rim * 0.09, cy - rim * 0.96, rim * 0.18, rim * 0.9, rim * 0.05, a, cx, cy, uid)
        for a in range(0, 360, 72)
    )
    cal = ""
    if caliper:
        cal = '<path d="M%g %g a%g %g 0 0 1 %g %g" stroke="%s" stroke-width="%g" fill="none" stroke-linecap="round"/>' % (
            cx - rim * 0.62, cy - rim * 0.18, rim * 0.64, rim * 0.64, rim * 0.5, -rim * 0.58, caliper, rim * 0.16)
    return (
        '<circle cx="%g" cy="%g" r="%g" fill="#08090d"/>'
        '<circle cx="%g" cy="%g" r="%g" fill="none" stroke="#1d2029" stroke-width="%g"/>'
        '<circle cx="%g" cy="%g" r="%g" fill="#0c0e13"/>%s%s'
        '<circle cx="%g" cy="%g" r="%g" fill="none" stroke="url(#%s-rim)" stroke-width="%g"/>'
        '<circle cx="%g" cy="%g" r="%g" fill="#2a2d36"/><circle cx="%g" cy="%g" r="%g" fill="#cf03c3"/>'
    ) % (cx, cy, tire, cx, cy, tire - 10, 6, cx, cy, rim, cal, spokes, cx, cy, rim - 5, uid, 10,
         cx, cy, rim * 0.2, cx, cy, rim * 0.07)


def vehicle(uid, kind="coupe", paint="#cf03c3", paint2=None, glass="#0a0d16", stripes=None,
            caliper=None, logo=False, glow=True):
    """One vehicle as an SVG <g>; gradients are prefixed with uid."""
    k = KINDS[kind]
    top, bot = shade(paint, 0.35), shade(paint, -0.62)
    if paint2:
        fill = (
            '<linearGradient id="{u}-hue" x1="0" x2="1"><stop offset="0" stop-color="{a}"/>'
            '<stop offset="1" stop-color="{b}"/></linearGradient>'
        ).format(u=uid, a=paint, b=paint2)
        base = "url(#%s-hue)" % uid
    else:
        fill, base = "", paint
    defs = (
        "<defs>{fill}"
        '<linearGradient id="{u}-shade" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0" stop-color="#fff" stop-opacity=".42"/><stop offset=".3" stop-color="#fff" stop-opacity=".08"/>'
        '<stop offset=".52" stop-color="#000" stop-opacity="0"/><stop offset=".78" stop-color="#000" stop-opacity=".38"/>'
        '<stop offset="1" stop-color="#000" stop-opacity=".72"/></linearGradient>'
        '<linearGradient id="{u}-sheen" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/>'
        '<stop offset=".3" stop-color="#fff" stop-opacity=".1"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/>'
        '<stop offset=".7" stop-color="#fff" stop-opacity="0"/><stop offset=".78" stop-color="#fff" stop-opacity=".1"/>'
        '<stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
        '<linearGradient id="{u}-glass" x1="0" y1="0" x2=".6" y2="1"><stop offset="0" stop-color="{g1}"/>'
        '<stop offset=".55" stop-color="{g}"/><stop offset="1" stop-color="{g2}"/></linearGradient>'
        '<linearGradient id="{u}-rim" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#c9ccd6"/>'
        '<stop offset=".5" stop-color="#5b5f6b"/><stop offset="1" stop-color="#9aa0ad"/></linearGradient>'
        '<clipPath id="{u}-clip"><path d="{body}"/></clipPath>'
        '<clipPath id="{u}-well"><rect width="2048" height="{sill}"/></clipPath>'
        "</defs>"
    ).format(fill=fill, u=uid, g=glass, g1=shade(glass, 0.28), g2=shade(glass, -0.5), body=k["body"], sill=k["sill_y"])
    arches = "".join(
        '<circle cx="%g" cy="%g" r="%g" fill="#050609"/>' % (x, y, k["tire"] + 16) for x, y in k["wheels"]
    )
    # wheel wells: dark behind the arch cut-outs, stopping at the sill
    parts = [defs, '<g clip-path="url(#%s-well)">' % uid, arches, "</g>"]
    parts.append('<path d="%s" fill="%s"/>' % (k["body"], base))
    if stripes:
        for i, c in enumerate(stripes):
            parts.append('<g clip-path="url(#%s-clip)"><rect x="0" y="%g" width="2048" height="16" fill="%s"/></g>'
                         % (uid, 470 + i * 26, c))
    if logo:
        parts.append(
            '<g clip-path="url(#%s-clip)"><text x="1360" y="370" text-anchor="middle" '
            'font-family="Satoshi,system-ui,sans-serif" font-weight="700" font-size="80" fill="#fff" '
            'letter-spacing="2">TEXAS WRAP &amp; TINT</text>'
            '<rect x="960" y="410" width="800" height="10" fill="#8ffcf9"/></g>' % uid
        )
    parts.append('<path d="%s" fill="url(#%s-shade)"/>' % (k["body"], uid))
    parts.append('<path d="%s" fill="url(#%s-sheen)"/>' % (k["body"], uid))
    parts.append('<path d="%s" fill="url(#%s-glass)" stroke="%s" stroke-width="6"/>' % (k["glass"], uid, bot))
    for p in k["pillars"]:
        parts.append('<path d="%s" stroke="%s" stroke-width="22" stroke-linecap="round"/>' % (p, bot))
    for p in k["seams"]:
        parts.append('<path d="%s" stroke="#000" stroke-opacity=".45" stroke-width="3" fill="none"/>' % p)
    parts.append('<path d="%s" stroke="#fff" stroke-opacity=".38" stroke-width="3" fill="none"/>' % k["belt"])
    parts.append('<path d="%s" stroke="#000" stroke-opacity=".5" stroke-width="10" fill="none"/>' % k["sill"])
    parts.append('<path d="%s" stroke="#000" stroke-opacity=".55" stroke-width="9" stroke-linecap="round"/>' % k["handle"])
    parts.append('<path d="%s" fill="%s"/>' % (k["mirror"], top if not paint2 else shade(paint, 0.1)))
    head = "#eafcff" if glow else "#cfd6e0"
    parts.append('<path d="%s" fill="%s"/>' % (k["lights"]["head"], head))
    parts.append('<path d="%s" fill="#ff2a4f"/>' % k["lights"]["tail"])
    parts.append('<path d="%s" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="2"/>' % k["body"])
    for x, y in k["wheels"]:
        parts.append(wheel(uid, x, y, k["tire"], k["rim"], caliper))
    return "<g>%s</g>" % "".join(parts)


# ---------------------------------------------------------------- the PPF car and its panels

def rect_clip(x0, x1, y0=0, y1=723):
    return "M%g %gH%gV%gH%gZ" % (x0, y0, x1, y1, x0)


# each panel: the body shape cut to a region, with the glass taken out
PANELS = {
    "bumper": "M0 496L60 496L300 466L318 470L330 700H0Z",
    "hood": "M0 0H772V412L300 466L60 496L0 498Z",
    "fender-far": "M300 466L772 412L800 412L800 462L300 520Z",
    "fender-near": "M300 520L800 462L818 462L842 632L330 632L318 530Z",
    "mirrors": None,
    "roof": "M780 0H1720V384L780 384Z",
    "doors": "M824 372H1318L1300 600H842Z",
    "rear": "M1318 0H1900V630H1318ZM600 600H1318V640H600Z",
    "rear-bumper": "M1880 440H2048V700H1880Z",
}


def car_svg():
    body = COUPE["body"]
    out = {}
    out["car"] = (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 2048 723" width="2048" height="723">%s</svg>\n'
        % vehicle("c", "coupe", paint="#d0129e", caliper="#8ffcf9")
    )
    for name, region in PANELS.items():
        if region is None:
            shape = '<path d="%s" fill="#00ffff"/>' % COUPE["mirror"]
        else:
            shape = (
                '<defs><clipPath id="b"><path d="%s"/></clipPath>'
                '<mask id="m"><path d="%s" fill="#fff"/><path d="%s" fill="#000" stroke="#000" stroke-width="10"/>'
                '<path d="%s" stroke="#000" stroke-width="22"/></mask></defs>'
                '<g clip-path="url(#b)" mask="url(#m)"><rect width="2048" height="723" fill="#00ffff"/></g>'
            ) % (body, region, COUPE["glass"], COUPE["pillars"][0])
        out["panel-" + name] = (
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 2048 723" width="2048" height="723">%s</svg>\n' % shape
        )
    return out


# ---------------------------------------------------------------- scenes

def scene(name, w, h, kind, paint, car_w, cx=0.5, floor=0.66, **kw):
    """A dark studio bay with one vehicle on a reflective floor."""
    scale = w * car_w / 2048
    tx, ty = w * cx - 1024 * scale, h * floor - 700 * scale
    car = vehicle("v", kind, paint, **kw)
    lights = "".join(
        '<rect x="%g" y="%g" width="%g" height="%g" rx="%g" fill="#fff" opacity="%g"/>'
        % (w * x - w * 0.11, h * 0.1 + h * 0.035 * i, w * 0.22, h * 0.012, h * 0.006, 0.55 - i * 0.12)
        for x in (0.2, 0.5, 0.8) for i in range(2)
    )
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
        "<defs>"
        '<linearGradient id="wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0c0f1a"/>'
        '<stop offset="1" stop-color="#1b1e2b"/></linearGradient>'
        '<linearGradient id="floor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a2d3a"/>'
        '<stop offset="1" stop-color="#07080d"/></linearGradient>'
        '<radialGradient id="pink" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#cf03c3" stop-opacity=".45"/>'
        '<stop offset="1" stop-color="#cf03c3" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="cyan" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#8ffcf9" stop-opacity=".28"/>'
        '<stop offset="1" stop-color="#8ffcf9" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="pool" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#000" stop-opacity=".85"/>'
        '<stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>'
        '<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".3"/>'
        '<stop offset=".35" stop-color="#fff" stop-opacity="0"/></linearGradient>'
        '<mask id="refl"><rect y="{fy}" width="{w}" height="{h}" fill="url(#fade)"/></mask>'
        '<filter id="soft" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="{blur}"/></filter>'
        "</defs>"
        '<rect width="{w}" height="{h}" fill="url(#wall)"/>'
        '<g filter="url(#soft)">{lights}</g>'
        '<rect y="{fy}" width="{w}" height="{fh}" fill="url(#floor)"/>'
        '<ellipse cx="{gx1}" cy="{fy}" rx="{gr}" ry="{gr2}" fill="url(#pink)"/>'
        '<ellipse cx="{gx2}" cy="{gy2}" rx="{gr}" ry="{gr2}" fill="url(#cyan)"/>'
        '<g mask="url(#refl)"><g transform="translate({tx} {ry}) scale({s} {ns})">{car}</g></g>'
        '<ellipse cx="{cxp}" cy="{fy}" rx="{pr}" ry="{pr2}" fill="url(#pool)"/>'
        '<g transform="translate({tx} {ty}) scale({s})">{car}</g>'
        "</svg>\n"
    ).format(
        w=w, h=h, fy=h * floor, fh=h * (1 - floor), blur=h * 0.012, lights=lights,
        gx1=w * 0.28, gx2=w * 0.74, gy2=h * floor * 0.7, gr=w * 0.42, gr2=h * 0.42,
        tx=tx, ty=ty, ry=h * floor + 700 * scale, s=scale, ns=-scale, car=car,
        cxp=w * cx, pr=1000 * scale, pr2=40 * scale,
    )


SCENES = [
    # name, width, height, vehicle, paint, share of width the vehicle fills, extras
    ("hero", 1920, 1080, "coupe", "#59622f", 0.54, dict(caliper="#cf03c3", floor=0.55)),
    ("amg", 1800, 1191, "coupe", "#9ea4ad", 0.44, dict(cx=0.5)),
    ("green-911", 1800, 1047, "coupe", "#1f3a2c", 0.42, dict(cx=0.46, caliper="#ffd23f")),
    ("white-911", 900, 1350, "coupe", "#e9ecef", 0.9, dict(floor=0.62)),
    ("ram", 900, 1200, "truck", "#14161c", 0.9, dict(floor=0.64)),
    ("martini", 1000, 1000, "coupe", "#f3f4f6", 0.84, dict(stripes=["#0a2a6b", "#d6142c", "#5fa8e8"])),
    ("bentley", 1000, 1000, "suv", "#e8661c", 0.84),
    ("orange", 680, 510, "coupe", "#f36a10", 0.82, dict(caliper="#111")),
    ("ppf", 1600, 733, "coupe", "#6d717a", 0.5, dict(cx=0.62)),
    ("color-ppf", 800, 450, "coupe", "#7b2ff7", 0.78, dict(paint2="#ff7a1a")),
    ("fleet", 1200, 630, "van", "#5b0fae", 0.7, dict(cx=0.46, logo=True)),
    ("tint", 1200, 630, "suv", "#3b3f48", 0.64, dict(glass="#020204", floor=0.72)),
]


def main():
    files = car_svg()
    for name, w, h, kind, paint, car_w, *rest in SCENES:
        extra = rest[0] if rest else {}
        extra = dict(extra)
        sc = {k: extra.pop(k) for k in ("cx", "floor") if k in extra}
        files[name] = scene(name, w, h, kind, paint, car_w, **sc, **extra)
    for name, svg in files.items():
        with open(os.path.join(HERE, name + ".svg"), "w", encoding="utf-8") as f:
            f.write(svg)
        print("%-20s %6.1f KB" % (name + ".svg", len(svg) / 1024))


if __name__ == "__main__":
    main()
