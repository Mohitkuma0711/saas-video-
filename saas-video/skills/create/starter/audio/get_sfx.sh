#!/bin/sh
# Downloads the Mixkit sound effects listed in CREDITS.txt (free to use in videos, not to re-share as files). Run in the project folder.
set -e
mkdir -p audio/sfx
sed -nE 's/^`([a-z0-9-]+\.mp3)`.*(https:\/\/assets\.mixkit\.co\/[^ ]+\.mp3).*/\1 \2/p' audio/CREDITS.txt | while read -r f u; do
  [ -s "audio/sfx/$f" ] || curl -fsSL -o "audio/sfx/$f" "$u"
done
