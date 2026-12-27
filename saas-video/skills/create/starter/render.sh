#!/bin/sh
# Renders the picture once, then adds each sound mix. Run inside the project folder.
set -e
/Applications/EffectCraft.app/Contents/MacOS/effectcraft-cli render --gpu --project "Launch video.ecproj" --comp "LAUNCH VIDEO" --out tmp/picture.mp4 --bitrate 24000 --audio off
for m in full no_music; do n=launch-video; [ $m = full ] || n=launch-video-no-music
ffmpeg -y -v error -i tmp/picture.mp4 -i audio/mix_$m.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -shortest -movflags +faststart out/$n.mp4; done
ls -lh out/*.mp4
