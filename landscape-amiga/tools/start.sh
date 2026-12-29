#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
workshop=~/oldcad-data
display_number=${1:-1581}
case "$display_number" in
    158[0-9]) ;;
    *) echo 'Use a job display from 1580 to 1589.' >&2; exit 2 ;;
esac
source "$workshop/shared/amiga/hidden-display.sh"
export DISPLAY=:$display_number LP_NUM_THREADS=1 LIBGL_ALWAYS_SOFTWARE=true
export __EGL_VENDOR_LIBRARY_FILENAMES=/usr/share/glvnd/egl_vendor.d/50_mesa.json
if xdpyinfo >/dev/null 2>&1; then
    echo "Display $DISPLAY already has a server." >&2
    exit 1
fi
mkdir -p "base-$display_number"
Xvfb "$DISPLAY" -screen 0 1280x1024x24 -nolisten tcp >"xvfb-$display_number.log" 2>&1 &
display_pid=$!
emulator_pid=
cleanup() {
    if [[ -n "$emulator_pid" ]]; then
        kill "$emulator_pid" 2>/dev/null || true
        wait "$emulator_pid" 2>/dev/null || true
    fi
    kill "$display_pid" 2>/dev/null || true
    wait "$display_pid" 2>/dev/null || true
}
trap cleanup EXIT
trap 'exit 130' INT
trap 'exit 143' TERM
hidden_ready "$display_number"
kill -0 "$display_pid"
"$workshop/shared/amiga/root/usr/bin/fs-uae" \
    --base-dir="$PWD/base-$display_number" \
    --amiga-model=A1200 --kickstart-file="$workshop/shared/amiga/KICK31.ROM" \
    --cpu=68020 --fast-memory=8192 \
    --hard-drive-0="$PWD/system" --hard-drive-0-label=System \
    --hard-drive-1="$PWD/output" --hard-drive-1-label=Drawings \
    --fullscreen=0 --window-width=960 --window-height=768 --volume=0 \
    --automatic-input-grab=1 --floppy-drive-0-sounds=off \
    >"uae-$display_number.log" 2>&1 &
emulator_pid=$!
echo "$$ $display_pid $emulator_pid" > "run-$display_number.pids"
wait "$emulator_pid"
