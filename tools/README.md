# Brand Buzzer site: source and build tools

The live site (repo root) is **generated** from the files in this folder. Edit the source here, then rebuild. Don't hand-edit the HTML files in the repo root: the next build overwrites them.

## Files

- `tpl2.html`: the whole site template. It holds the CSS, layout, router, page builders, service data (`SV`, including the `st`/`sd` SEO titles and descriptions), blog posts (`BLOG`), resources (`RES`), `META` titles and schema. At build time, `/*DATA*/` is replaced with `data.json`.
- `data.json`: projects, case studies and press coverage.
- `build-static.js`: opens every route in Chromium (Playwright) and writes one static `index.html` per URL. Inner pages are built without the homepage markup and without the generic homepage FAQPage (roadmap R0). The router does a full page load when someone navigates back to `/`.
- `seo-files.py`: writes `sitemap.xml`, `robots.txt`, `blog/feed.xml`, `llms.txt` and `404.html`.
- `apply_overrides.py` and `overrides/*.json`: per-post SEO extras (custom title, post FAQPage JSON-LD, hero alt). They also remove the generic FAQPage from pages that carry their own.
- `build.sh`: runs all of the above and copies the generated pages into the repo root.

## Rebuild

```
npm i playwright && npx playwright install chromium   # once
bash tools/build.sh
git add -A && git commit -m "..." && git push
```

`blog/feed.xml` is kept as it is in the repo, because its publish dates are maintained by hand.

## Rules

- Never publish bank details, account numbers, IFSC or GST.
- No invented metrics, clients or numbers.
- New visible copy and new media need the owner's approval before they go live.
