#!/bin/bash
set -euo pipefail
mkdir -p build
clang++ -std=c++17 -O3 src/sound.cpp -o build/sound
build/sound | ffmpeg -v error -y -f f32le -ar 48000 -ac 2 -i - -c:a pcm_s24le build/sound.wav
