# bash ~/.claude/skills/paper-collage-film/new.sh <project folder>
set -e; K="$(cd "$(dirname "$0")" && pwd)"; [ -e "$1/web/film.js" ] && { echo "$1 already holds a film, not touching it"; exit 1; }
A="$K/assets"; [ -f "$A/hand.png" ] || A="$K/../../examples/aygramm/paper-collage-film/assets"; [ -f "$A/hand.png" ] || { echo "the people and hand pictures are missing: install the skill with --with-examples (they live in examples/aygramm/paper-collage-film/assets/)"; exit 1; }
mkdir -p "$1"; cp -r "$K/template/." "$1/"; cp "$A"/people/* "$A/hand.png" "$1/web/tex/"; mkdir -p "$1/audio/music" "$1/audio/vo" "$1/raw" "$1/stills" "$1/renders"; echo "ready: $1"
