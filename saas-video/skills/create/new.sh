#!/bin/sh
# Copies the working launch video project into a new folder. usage: new.sh <folder>
set -e
[ -n "$1" ] || { echo "usage: new.sh <folder>"; exit 1; }
[ -e "$1" ] && { echo "$1 already exists, choose another name"; exit 1; }
cp -R "$(dirname "$0")/starter" "$1"; mkdir -p "$1/tmp" "$1/out/qa" "$HOME/Library/Fonts"
for f in "$1"/assets/fonts/*.ttf; do [ -e "$HOME/Library/Fonts/$(basename "$f")" ] || cp "$f" "$HOME/Library/Fonts/"; done
[ -d "$1/audio/sfx" ] || (cd "$1" && sh audio/get_sfx.sh)
echo "Ready: $1"
