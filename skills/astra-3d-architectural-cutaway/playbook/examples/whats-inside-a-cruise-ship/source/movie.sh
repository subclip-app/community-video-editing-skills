#!/bin/bash
set -euo pipefail
bash build.sh
bash sound.sh
bash export.sh
mkdir -p review
bash render.sh 360 0 720 1 4 review/preview.mp4
bash render.sh 1080 0 720 1 12 build/master.mp4
bash finish.sh
bash verify.sh
