#!/usr/bin/env bash
# Boot a private mCAD installation on a free, hidden Xvfb display.
set -euo pipefail

if [[ $# -lt 2 || $# -gt 3 || ! $1 =~ ^[1-9][0-9]{1,4}$ ]]; then
    echo 'Usage: run-hidden.sh DISPLAY_NUMBER WORKDIR [AMIGA_DRAWING_PATH]' >&2
    exit 2
fi
display=$1
drawing=${3:-}
if [[ -n $drawing && ! $drawing =~ ^[A-Za-z0-9_.:/-]+$ ]]; then
    echo 'Use a simple Amiga filename or volume path, such as Results:example.cad.' >&2
    exit 2
fi

program=$(cd -- "$(dirname -- "$0")/.." && pwd -P)
repo=$(cd -- "$program/../.." && pwd -P)
. "$repo/shared/tools/hidden-display.sh"
export DISPLAY=":$display" LIBGL_ALWAYS_SOFTWARE=1 __GLX_VENDOR_LIBRARY_NAME=mesa
if xdpyinfo >/dev/null 2>&1; then
    echo "Display $DISPLAY is already in use." >&2
    exit 1
fi

mkdir -p -- "$2"
cd -- "$2"
work=$(pwd -P)
mkdir -p base output
if [[ ! -d system ]]; then
    mkdir system
    source_tree=("$program"/original/x/*-files)
    cp -a -- "${source_tree[0]}/." system/
fi
printf 'CD SYS:\nstack 30000\nSYS:mCAD%s\n' "${drawing:+ $drawing}" > system/s/startup-sequence

export XDG_CONFIG_HOME="$work/base/config" XDG_DATA_HOME="$work/base/data"
export XDG_CACHE_HOME="$work/base/cache" LP_NUM_THREADS=1
Xvfb "$DISPLAY" -screen 0 1024x768x24 -nolisten tcp -extension GLX > x11.log 2>&1 &
xpid=$!
trap 'kill "$xpid" 2>/dev/null || true; wait "$xpid" 2>/dev/null || true' EXIT
hidden_ready "$display"
kill -0 "$xpid"

"$repo/shared/amiga/root/usr/bin/fs-uae" --video-driver=sdl --base-dir="$work/base" \
    --amiga-model=A1200 --kickstart-file="$repo/shared/amiga/KICK31.ROM" \
    --fast-memory=8192 --window-width=960 --window-height=720 --fullscreen=0 \
    --volume=0 --initial-input-grab=1 --automatic-input-grab=1 \
    --hard-drive-0="$work/system" --hard-drive-0-label=mCAD \
    --hard-drive-1="$work/output" --hard-drive-1-label=Results \
    --hard-drive-1-boot-priority=-128 > fs-uae.log 2>&1 &
upid=$!
trap 'kill "$upid" 2>/dev/null || true; wait "$upid" 2>/dev/null || true; exit 0' HUP INT TERM
wait "$upid"
