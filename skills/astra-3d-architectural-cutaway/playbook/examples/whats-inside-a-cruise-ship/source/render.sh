#!/bin/bash
set -euo pipefail
width=$1
frames=$3
output=$6
build/voyage "$1" "$2" "$3" "$4" "$5" | ffmpeg -y -v error -f rawvideo -pix_fmt rgba -s "${width}x$((width*16/9))" -r 30 -i - -pix_fmt yuv420p -c:v libx264 -preset fast -crf 14 -movflags +faststart "$output"
