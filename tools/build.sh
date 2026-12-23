#!/usr/bin/env bash
# Rebuild the static site from source. Run from the repo root:  bash tools/build.sh
# Needs: python3, node, and Playwright (npm i playwright && npx playwright install chromium)
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"; T="$ROOT/tools"
SRC="$(mktemp -d)"; OUT="$(mktemp -d)"
# 1. source page = template + data, served with the repo's assets
python3 -c "import sys;t=open(sys.argv[1]).read();open(sys.argv[3],'w').write(t.replace('/*DATA*/',open(sys.argv[2]).read()))" "$T/tpl2.html" "$T/data.json" "$SRC/index.html"
for d in img media js downloads; do ln -s "$ROOT/$d" "$SRC/$d"; done
cp "$ROOT/favicon.ico" "$ROOT/site.webmanifest" "$SRC/" 2>/dev/null || true
PORT=${BB_PORT:-8765}
(cd "$SRC" && python3 -m http.server "$PORT" >/dev/null 2>&1) & SRV=$!
trap 'kill $SRV 2>/dev/null || true' EXIT
sleep 1
# 2. render every route to static HTML, then sitemap/robots/feed/llms/404, then per-post overrides
BB_URL="http://localhost:$PORT/" BB_OUT="$OUT" node "$T/build-static.js"
BB_OUT="$OUT" python3 "$T/seo-files.py"
BB_OUT="$OUT" python3 "$T/apply_overrides.py"
rm -f "$OUT/routes.json" "$OUT/posts.json"
# blog/feed.xml keeps the hand-maintained publish dates already in the repo
[ -f "$ROOT/blog/feed.xml" ] && cp "$ROOT/blog/feed.xml" "$OUT/blog/feed.xml"
# 3. copy the generated pages into the repo (assets stay where they are)
(cd "$OUT" && find . -type f \( -name '*.html' -o -name '*.xml' -o -name '*.txt' \) | while read -r f; do mkdir -p "$ROOT/$(dirname "$f")"; cp "$f" "$ROOT/$f"; done)
echo "Built $(find "$OUT" -name index.html | wc -l) pages into $ROOT"
