---
name: create
description: Make a 60-second launch video for a SaaS product in EffectCraft (an open-source After Effects-style app), with animated scenes, an expressive AI voiceover synced to the on-screen words, and an original score played on real instruments. Use when the user types /saas-video:create or asks for a SaaS launch trailer, product video or promo film for X, LinkedIn or a website.
argument-hint: "[product name, website, and what the video should say]"
---

# SaaS launch video

Request: $ARGUMENTS

## Setup (first time only)
Check what is missing, tell the user what each item is and its size, and ask before installing or downloading anything:
- `uv` and `ffmpeg`
- EffectCraft in `/Applications`: https://github.com/storytold/effectcraft/releases
- GarageBand with its instrument library (App Store, then open it once)
- The voice model `mlx-community/chatterbox-fp16` and `mlx-community/whisper-large-v3-turbo` download from Hugging Face the first time a voice line is recorded

## Start
1. `sh <this skill's folder>/new.sh <new project folder>` copies the working project and fetches the sound effects. Never edit `starter/` for a one-off video.
2. Ask for what is missing: product name, website, launch line, button text, address on the end card. Read the website for its own words, colours and logo. Never invent features, customers, numbers or prices.
3. Work inside the new folder. `./build.sh` rebuilds `Launch video.ecproj` from the scripts, so change the scripts, not the project file. If the user edited the project by hand in EffectCraft, ask before rebuilding.

The starter is a demo for a made-up product called Acme, without recorded voice lines. Replace all of its words, then record.

## Files
| File | What it holds |
|---|---|
| `brand.js` | name, tagline, button, address and colours. Change this first |
| `lib.jsx` | fonts, `svg()`, `txt()`, `key()` easing helpers |
| `scenes.jsx` | ten scenes and the main comp `LAUNCH VIDEO` |
| `timing.json` | tempo and the bar each scene starts on |
| `audio/lines.json` | voice lines: id, words, how strongly to act (0.55 calm to 0.85 thrilled) |
| `audio/run_voice.sh` | records the lines |
| `audio/words.py`, `audio/cues.py` | find when each word is spoken and move the on-screen words to match |
| `audio/score/score.py`, `audio/score/sampler.py` | the original score (D major, 122 BPM) and the player for GarageBand's recorded instruments |
| `audio/mix.py` | voice, music and effects, ducked and levelled to -14 LUFS |
| `audio/mcpframes.py` | contact sheet of any moments: `python3 audio/mcpframes.py out/qa/x.png 1.5 8 20` |

## Order of work
1. **Script.** Edit `audio/lines.json`. If the voice says the product name wrong, spell it by sound here; on screen it stays correct. Put the name in `initial_prompt` in `voice.py` and `words.py`.
2. **Voice.** `./audio/run_voice.sh audio/ref_female.wav audio/vo 4` in the background. `ref_female.wav` is synthetic (Kokoro's built-in voice af_heart), not a real person. Re-read one line by adding its id at the end. Every line should say `words 1.0`.
3. **Timing.** `./audio/py.sh audio/words.py audio/vo` then `python3 audio/cues.py`. The spoken words that trigger on-screen moments are listed in `cues.py`: change them to match the new script. No line may have negative spare time.
4. **Scenes.** Edit, `./build.sh`, look at contact sheets, fix, repeat. Use the product's real logo in `lockup()` and `mark()`.
5. **Mix** (needs the voice lines and steps 2 and 3 done). `./audio/py.sh audio/mix.py audio/vo`. The voice should sit 8 dB or more above drums and music while she speaks.
6. **Render.** `./render.sh` gives `out/launch-video.mp4` and a version with no music.
7. **Check** the finished file: contact sheet, loudness near -14 LUFS, and a Whisper pass that hears the right words.

## What makes it work
- Big type, one idea per scene, cuts on the beat, and one near-silent moment before everything comes back.
- Feeds play muted, so every scene must make sense from its on-screen words.
- Write a new tune for each product: change `CH`, `HALF` and `SONG` in `score.py`. Each phrase must land on a note of its chord. Never copy a company's music.
- Never post anything without a clear yes from the user.

## EffectCraft notes
- `/Applications/EffectCraft.app/Contents/MacOS/effectcraft-cli`; `script file.jsx --empty --save-as X.ecproj` runs After Effects-style scripts.
- `__call('edit.pasteSvg', …)` imports SVG as real shape layers. Paste under a unique name, because duplicate names pick the wrong layer.
- Scripts can read images in the project but not text files, so put data into the script when building.
- The fonts in `assets/fonts` must be in `~/Library/Fonts` (`new.sh` puts them there).
- Music needs GarageBand with its instrument library installed. The recordings are read in place, never copied.
