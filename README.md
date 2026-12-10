# Texas Wrap & Tint — website and brand

One-page website and logo set for Texas Wrap & Tint (Dallas): paint protection film, wraps and window tint.

Live preview: https://www.benweidesign.com/texas-wrap-tint-site/

The live preview is the `share/` copy, served by GitHub Pages from the `gh-pages` branch.

| Path | What it is |
| --- | --- |
| `index.html` | The website, one file. Pictures load from `img/`. |
| `img/` | Placeholder pictures drawn as SVG by `img/make-img.py`: the PPF car and its panel shapes, and studio scenes standing in for shop photos. |
| `brand/` | Logo files (SVG and `png/`), the brand sheet (`brand/index.html`) and `make-brand.py`, which draws every logo file. |
| `share/` | Self-contained copy of the site with local pictures and fonts and a "design preview" strip. Built by `build-share.py`. |
| `share-src/` | Font files that `build-share.py` copies into `share/`. |

## Run it

```bash
python3 -m http.server 5184
```

Then open `http://localhost:5184/` for the site and `http://localhost:5184/brand/` for the brand sheet.

## Rebuild

```bash
python3 -I brand/make-brand.py
```

```bash
python3 -I img/make-img.py
```

```bash
python3 -I build-share.py
```

## Update the live preview

After changing `index.html`, rebuild `share/`, commit, then push both branches:

```bash
python3 -I build-share.py --html-only
```

```bash
git push origin main
```

```bash
git subtree push --prefix share origin gh-pages
```

## Still to replace

Every picture is a drawn placeholder; swap in the shop's own photos (same proportions) when they exist. Reviews, the Google rating, blog posts, phone `(214) 555-0123`, email `hello@example.com`, street address and social links are placeholders too. The marketing claims (XPEL certification, 1000+ cars, warranties, prices) still need checking against what the shop actually offers.
