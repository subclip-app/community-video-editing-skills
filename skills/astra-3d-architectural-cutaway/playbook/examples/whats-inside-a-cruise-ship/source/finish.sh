#!/bin/bash
set -euo pipefail
mkdir -p film
ffmpeg -v error -y -i build/master.mp4 -i build/sound.wav -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 256k -movflags +faststart -metadata title="What's Inside a Cruise Ship?" film/Voyage.mp4
ffmpeg -v error -y -i film/Voyage.mp4 -vf scale=360:640:flags=lanczos -c:v libx264 -preset fast -crf 19 -c:a copy -movflags +faststart film/Preview.mp4
ffmpeg -v error -y -i film/Voyage.mp4 -vf 'fps=1,scale=216:384,tile=6x4' -frames:v 1 -q:v 2 review/final.jpg
ffmpeg -v error -y -i film/Voyage.mp4 -frames:v 1 -q:v 1 film/Opening.jpg
