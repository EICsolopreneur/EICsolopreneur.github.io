#!/usr/bin/env bash
# Netlify — ingyenes csomag, kereskedelmi használat engedélyezett.
set -euo pipefail
cd "$(dirname "$0")/.."
[ -d site ] || { echo "Hiányzik a site/ mappa — futtasd: python3 build.py"; exit 1; }
npx --yes netlify-cli@latest deploy --dir=site --prod
