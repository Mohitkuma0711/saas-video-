#!/bin/sh
# runs a helper with the audio libraries (downloaded by uv on first use)
uv run --no-project --python 3.12 --with mlx-audio --with mlx-whisper --with soundfile --with scipy python "$@"
