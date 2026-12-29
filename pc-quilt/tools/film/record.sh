#!/usr/bin/env bash
# Capture a narrated take from a private, already installed guest.
set -euo pipefail
if (( $# != 3 )); then
    echo 'Usage: record.sh INSTALLED-TAKE-DIR DISPLAY-NUMBER CAPTURE-DIR' >&2
    exit 2
fi
here=$(cd "$(dirname "$0")" && pwd)
plan=${PCQUILT_PLAN:-"$here/../plan/tools"}
export W N DISPLAY XAUTHORITY
W=$(realpath "$1")
N=$2
DISPLAY=":$N"
XAUTHORITY="$W/xauthority-$N"

"$plan/run-hidden" "$W" "$N" &
launcher=$!
cleanup() {
    kill -TERM "$launcher" 2>/dev/null || true
    wait "$launcher" || true
}
trap cleanup EXIT
trap 'exit 130' INT TERM

# Wait for Windows to replace the text-mode boot window with the VGA guest.
window=
for ((attempt = 0; attempt < 60; attempt++)); do
    kill -0 "$launcher"
    window=$(xdotool search --onlyvisible --name DOSBox 2>/dev/null | head -1) || true
    if [[ -n "$window" ]]; then
        geometry=$(xdotool getwindowgeometry "$window")
        [[ $geometry == *'640x480'* ]] && break
    fi
    sleep .3
done
[[ -n "$window" && ${geometry:-} == *'640x480'* ]] || exit 1
sleep 4
xdotool windowmove "$window" 0 0
xdotool mousemove 320 240 click 1
"$plan/rehearse" start
python3 "$here/take.py" "$plan/ui.py" "$3"
