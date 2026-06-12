#!/usr/bin/env bash
# verify-assets.sh — check all SOOP framework files and CDN import are reachable
# Run after starting the dev server on :8765

set -euo pipefail

BASE="${1:-http://127.0.0.1:8765}"

assets=(
  "index.html"
  "framework/block.js"
  "framework/compositions.js"
  "framework/transitions.js"
  "framework/layouts.js"
)

echo "=== Framework assets ==="
all_ok=true
for f in "${assets[@]}"; do
  code=$(curl -s -o /dev/null -w '%{http_code}' "$BASE/$f")
  if [ "$code" = "200" ]; then
    echo "  OK    $f"
  else
    echo "  FAIL  $f  (HTTP $code)"
    all_ok=false
  fi
done

echo "=== CDN imports ==="
code=$(curl -s -o /dev/null -w '%{http_code}' "https://esm.sh/animejs@4")
if [ "$code" = "200" ]; then
  echo "  OK    https://esm.sh/animejs@4"
else
  echo "  FAIL  https://esm.sh/animejs@4  (HTTP $code)"
  all_ok=false
fi

# Check Google Fonts CSS
code=$(curl -s -o /dev/null -w '%{http_code}' "https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght,SOFT@9..144,400..700,0..100")
if [ "$code" = "200" ]; then
  echo "  OK    Google Fonts (Fraunces)"
else
  echo "  WARN  Google Fonts (Fraunces) (HTTP $code)"
fi

echo ""
if $all_ok; then
  echo "All critical assets OK."
else
  echo "Some assets FAILED — check server root and network."
  exit 1
fi
