# saas-video

A Claude Code plugin that makes a 60-second launch video for a SaaS product: ten animated scenes built in EffectCraft, an expressive AI voiceover synced to the on-screen words, and an original score.

The starter project is a demo for a made-up product called Acme. Change `brand.js`, the script and the scenes to make it yours.

## Install

In Claude Code:

```
/plugin marketplace add Mohitkuma0711/saas-video-
/plugin install saas-video@saas-video
```

Then type `/saas-video:create` and say what your product does.

## Needs

- A Mac with Apple silicon, [uv](https://docs.astral.sh/uv/) and ffmpeg
- [EffectCraft](https://github.com/storytold/effectcraft/releases) in `/Applications`
- GarageBand with its instrument library (the music plays its recorded instruments)

The voice models download from Hugging Face the first time you record.

## Credits

Sound effects come from Mixkit and are downloaded on first use, because their licence does not allow re-sharing the files. See `saas-video/skills/create/starter/audio/CREDITS.txt`. Fonts are under the SIL Open Font License. The voice is AI-generated.
