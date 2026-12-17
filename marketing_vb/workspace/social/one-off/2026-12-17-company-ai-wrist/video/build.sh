#!/usr/bin/env bash
# Rebuild the one-off video: copy composition + real product imagery into a build dir
# outside the repo (Satoshi resolves via local()), lint the layout, render 4:5.
# Usage: bash build.sh [draft|looks|delivery]   (default: delivery)
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
MVB="$(cd "$HERE/../../../../.." && pwd)"                 # …/marketing_vb
SLUG=2026-12-17-company-ai-wrist
OUT="${XDG_CACHE_HOME:-$HOME/.cache}/mvb-social-video/oneoff-$SLUG/feed"
Q="${1:-delivery}"
W="$MVB/brand-assets/product-imagery/wrist"
mkdir -p "$OUT/assets"
cp "$HERE/composition/index.html" "$OUT/index.html"
cp "$W/hand-render-full.png" "$W/how-1-capture.webp" "$W/how-2-measure.webp" "$W/how-3-match-laptop.webp" \
   "$W/how-4-recommend.webp" "$W/use-case-jewelry.webp" "$W/use-case-watches.webp" "$W/use-case-wearables.webp" \
   "$W/use-case-health.webp" "$MVB/brand-assets/video/3dlook-logo-white.svg" "$OUT/assets/"
export HYPERFRAMES_NO_TELEMETRY=1 NPM_CONFIG_UPDATE_NOTIFIER=false NO_UPDATE_NOTIFIER=1
cd "$OUT"
npx --yes hyperframes@0.9.1 check --json > check.json || { cat check.json; exit 1; }
npx --yes hyperframes@0.9.1 render --quality "$Q" -o out.mp4
PRIV="${MVB_PRIVATE_REPO:-$HOME/3dlook-marketing-private}/social-video/$SLUG"
mkdir -p "$PRIV"
cp out.mp4 "$PRIV/$SLUG-feed.mp4"
ffprobe -v error -show_entries format=duration:stream=width,height -of csv=p=0 "$PRIV/$SLUG-feed.mp4"
