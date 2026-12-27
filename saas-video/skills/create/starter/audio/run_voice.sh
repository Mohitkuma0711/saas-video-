#!/bin/sh
# usage: run_voice.sh ref.wav outdir [takes] [ids]   (run from the project folder)
uv run --no-project --python 3.12 --with mlx-audio --with mlx-whisper --with soundfile --with scipy python audio/voice.py audio/lines.json "$@"
