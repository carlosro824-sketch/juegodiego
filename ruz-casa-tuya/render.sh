#!/usr/bin/env bash
# Requiere: node con three y playwright-core (NODE_PATH), ffmpeg, scipy y Kokoro en /opt/animaciones/voz
set -euo pipefail
cd "$(dirname "$0")" && mkdir -p out build
/opt/animaciones/voz/bin/python voz.py
python3 audio.py
node capture.cjs build/silent.mp4
ffmpeg -v error -y -i build/silent.mp4 -i build/audio.wav \
  -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 192k -movflags +faststart out/ruz-casa-tuya.mp4
rm -r build
