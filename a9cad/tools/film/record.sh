#!/usr/bin/env bash
# Record the rehearsed take from the box. A fresh, maximized A9CAD drawing must be open.
set -euo pipefail
scripts=$(cd "$(dirname "$0")" && pwd)
work=~/work/a9cad
cd "$work"
take=${1:?Give the take a new filename, e.g. take-01.mkv}
[[ $take =~ ^take-[[:alnum:]-]+\.mkv$ ]] || exit 2
ffmpeg -hide_banner -loglevel warning -n -f x11grab -framerate 30 -video_size 1152x648 \
    -i :1540 -an -c:v libx264 -threads 2 -preset ultrafast -crf 12 -pix_fmt yuv420p "$take" >record.log 2>&1 &
capture=$!
trap 'kill -INT "$capture" 2>/dev/null || true; wait "$capture" || true' EXIT
sleep .5
kill -0 "$capture"
python3 "$scripts/draft.py" "${2:-all}" --live
