# Texas Wrap & Tint — website and brand

One-page website and logo set for Texas Wrap & Tint (Dallas): paint protection film, wraps and window tint.

Live preview: https://www.benweidesign.com/texas-wrap-tint-site/

The live preview is the `share/` copy, served by GitHub Pages from the `gh-pages` branch.

| Path | What it is |
| --- | --- |
| `index.html` | The website, one file. Photos load from rodeowerkz.com. |
| `brand/` | Logo files (SVG and `png/`), the brand sheet (`brand/index.html`) and `make-brand.py`, which draws every logo file. |
| `share/` | Self-contained copy of the site with local photos and fonts and a "design preview" strip. Built by `build-share.py`. |
| `share-src/` | Original photos and font files that `build-share.py` shrinks into `share/`. |
| `index-rodeowerkz.html` | The page as it was before the rename from Rodeo Werkz. |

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

Customer reviews, three blog titles, the email address, phone, street address and every rodeowerkz.com link are still the Rodeo Werkz originals.
