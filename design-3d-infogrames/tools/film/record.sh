#!/usr/bin/env bash
# Record an already-open, empty Design 3D editor on a private display.
set -euo pipefail
if (( $# != 3 )) || [[ ! $1 =~ ^:127[0-9]$ || ! $2 =~ ^(build|reopen)$ ]]; then
    echo "Usage: $0 :1270-:1279 build|reopen OUTPUT_DIRECTORY" >&2
    exit 2
fi
export DISPLAY=$1
script_dir=$(dirname "$(realpath "$0")")
mode=$2
mkdir -p "$3"
out=$(realpath "$3")
export D3D_STILLS="$out/stills"
start_cue=${D3D_START:-0}
duration=$((308 - start_cue))
if [[ $mode == reopen ]]; then duration=36; fi

ffmpeg -hide_banner -loglevel warning -nostdin -y \
    -f x11grab -draw_mouse 0 -framerate 30 -video_size 1018x814 \
    -i "${DISPLAY}.0+131,105" -t "$duration" -an -c:v libx264rgb \
    -threads 2 -preset ultrafast -crf 0 "$out/$mode.mkv" \
    >"$out/$mode-capture.log" 2>&1 &
capture_pid=$!
trap 'kill -INT "$capture_pid" 2>/dev/null || true; wait "$capture_pid" 2>/dev/null || true' EXIT
sleep 1.5
python3 "$script_dir/take.py" "$mode" --start-cue "$start_cue" | tee "$out/$mode-actions.log"
wait "$capture_pid"
trap - EXIT
