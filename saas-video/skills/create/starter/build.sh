#!/bin/sh
# Rebuilds the whole EffectCraft project from the scripts. Run inside the project folder.
set -e
{ echo "var TM=$(cat timing.json); var S3=[0.9,1.6,2.3],S6=[0.2,1.4,2.6,4.2],S7=[1.3,2.2,3.2,4.9],S10=[0.35,1.6];"; [ -f cues.js ] && cat cues.js; cat brand.js lib.jsx scenes.jsx; } > tmp/build.jsx
/Applications/EffectCraft.app/Contents/MacOS/effectcraft-cli script tmp/build.jsx --empty --save-as "Launch video.ecproj"
