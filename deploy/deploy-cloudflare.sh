#!/usr/bin/env bash
# Cloudflare Pages — ingyenes, kereskedelmi használat engedélyezett.
set -euo pipefail
cd "$(dirname "$0")/.."
SITE="site"
[ -d "$SITE" ] || { echo "Hiányzik a site/ mappa — futtasd: python3 build.py"; exit 1; }
echo "Fájlok: $(find "$SITE" -type f | wc -l) · méret: $(du -sh "$SITE" | cut -f1)"
npx --yes wrangler@latest pages deploy "$SITE" --project-name "${1:-kimittud}"
