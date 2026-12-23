#!/usr/bin/env bash
# make.sh <story-name> <workdir> [out.mp4]  : voices -> scene -> sound -> render (4 parallel) -> mp4
set -euo pipefail
K="$(cd "$(dirname "$0")/.." && pwd)";S="$1";mkdir -p "$2";W="$(cd "$2" && pwd)";OUT="${3:-$W/$S.mp4}";PY="$W/ve/bin/python"
[ -f "$K/stories/$S.json" ] || { echo "no story $S"; exit 1; }
[ -x "$PY" ] || { python3 -m venv "$W/ve"; "$W/ve/bin/pip" -q install edge-tts numpy; }
[ -d "$W/node_modules/three" ] || (cd "$W" && { [ -f package.json ] || npm init -y >/dev/null; } && npm i --silent three@0.188.0)
"$PY" "$K/scripts/tts.py" "$K/stories/$S.json" "$W"
python3 "$K/scripts/build.py" "$K/stories/$S.json" "$K/stories/$S.js" "$W"
"$PY" "$K/scripts/mix.py" "$K/stories/$S.json" "$W"
if [ "${PREVIEW:-0}" = 1 ]; then rm -f "$W"/s*.jpg; node "$K/scripts/render.cjs" "$W" shots; ffmpeg -v error -y -i "$W/s%02d.jpg" -vf scale=330:-1,tile=6x4 -frames:v 1 "$W/preview.jpg"; echo "$W/preview.jpg"; exit; fi
[ "${LAST:-0}" = 1 ] || rm -rf "$W/f"; P=(); for i in 0 1 2 3; do node "$K/scripts/render.cjs" "$W" full $i 4 & P+=($!); done; for p in "${P[@]}"; do wait "$p"; done
ffmpeg -v error -y -framerate 24 -i "$W/f/%04d.jpg" -i "$W/mix.wav" -c:v libx264 -preset fast -crf 19 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart "$OUT"
ffmpeg -v error -y -i "$OUT" -vf "fps=2/3,scale=190:-1,tile=10x5" -frames:v 1 "$W/check.jpg"
ffprobe -v error -show_entries format=duration,size -of default=nw=1 "$OUT"; echo "$OUT"
