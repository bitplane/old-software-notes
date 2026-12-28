#!/usr/bin/env bash
# Capture one live take. Start with the private guest maximized and ready.
set -euo pipefail
[[ ${DISPLAY:-} =~ ^:176[0-9]$ ]]
tools=$(cd "$(dirname "$0")" && pwd)
window=$(xdotool search --onlyvisible --name DOSBox-X | tail -1)
[[ ! -e take.mkv ]]
ffmpeg -nostdin -hide_banner -loglevel info -nostats -thread_queue_size 128 \
    -f x11grab -framerate 30 -draw_mouse 0 -window_id "$window" -i "$DISPLAY" \
    -c:v libx264rgb -threads 3 -preset ultrafast -crf 0 take.mkv 2>capture.log &
capture=$!
cleanup() {
    kill -INT "$capture" 2>/dev/null || true
    wait "$capture" 2>/dev/null || true
}
trap cleanup EXIT
sleep 2
kill -0 "$capture"
"$tools/take.py" "$@" | tee take.log
sleep 1
