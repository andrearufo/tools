#!/bin/sh
# Usage: scripts/preview.sh <slug>  ->  <slug>/preview.png (light theme, 600x375) for the index cards.
set -e
cd "$(dirname "$0")/.."
[ -f "$1/index.html" ] || { echo "no $1/index.html"; exit 1; }
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --hide-scrollbars \
  --force-device-scale-factor=1 --blink-settings=preferredColorScheme=1 --window-size=960,600 \
  --virtual-time-budget=3000 --screenshot="$PWD/$1/preview.png" "file://$PWD/$1/index.html" 2>/dev/null
sips -Z 600 "$1/preview.png" >/dev/null
echo "$1/preview.png"
