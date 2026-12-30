#!/usr/bin/env bash
# Run in tools/box after launching FloorPlan Plus onto an empty drawing.
# FP_REHEARSE=1 runs the same guest actions quickly and saves inspection stills.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
source "$here/draw.sh"

timing=${1:-"$here/../plan/timing.tsv"}
rehearse=${FP_REHEARSE:-0}
capture_mouse
point 320 240
if [[ $rehearse = 0 ]]; then
    raw=$FP_WORK/raw
    mkdir -p "$raw"
    ffmpeg -hide_banner -nostdin -y -debug_ts -f x11grab -draw_mouse 0 \
        -framerate 30 -window_id "$(guest_window)" -video_size 640x480 -i "$DISPLAY" \
        -an -c:v libx264 -preset ultrafast -crf 12 -pix_fmt yuv444p -threads 2 \
        "$raw/take.mkv" >"$raw/ffmpeg.log" 2>&1 &
    recorder=$!
    trap 'kill -INT "$recorder" 2>/dev/null || true; wait "$recorder" || true' EXIT
    first=
    for _ in $(seq 100); do
        [[ -s $raw/ffmpeg.log ]] || { sleep .12; continue; }
        first=$(sed -nE 's/.*pkt_pts:([0-9]{12,}).*/\1/p' "$raw/ffmpeg.log" | head -1 || true)
        [[ -z $first ]] || break
        kill -0 "$recorder" || exit 1
        sleep .12
    done
    [[ -n $first ]]
    take_time=$EPOCHREALTIME
    printf '%s\t%s\n' "$first" "$take_time" > "$raw/clock.tsv"
fi

while IFS=$'\t' read -r name frame frames; do
    echo "Scene $name"
    if [[ $rehearse = 0 ]]; then
        scene_time=$(awk -v start="$take_time" -v frame="$frame" 'BEGIN {printf "%.6f", start + frame/30}')
        cue 0
    fi
    "scene_$name"
    if [[ $rehearse = 1 ]]; then
        shot "rehearsal-$name"
    else
        cue "$(awk -v frames="$frames" 'BEGIN {printf "%.6f", frames/30}')"
    fi
done < "$timing"
[[ $rehearse = 1 ]] || sleep 1
