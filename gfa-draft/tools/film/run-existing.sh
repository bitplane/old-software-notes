#!/usr/bin/env bash
set -euo pipefail
workshop=${OLDCAD_DATA:?Set OLDCAD_DATA to the workshop directory}
runtime=$(realpath "${1:?Pass the gfa-film directory from plan/start.sh}")
guest=$(realpath "${2:?Pass the writable Atari C drive directory}")
export DISPLAY=${3:?Pass the hidden display}
program=${4:-GFADRAFT.PRG}
[[ $DISPLAY =~ ^:92[0-9]$ && $program =~ ^[A-Z_]+\.PRG$ ]]
number=${DISPLAY#:}
[[ ! -e /tmp/.X11-unix/X$number && ! -e /tmp/.X$number-lock ]]
mkdir -p -- "$guest/../config"
cd -- "$guest/.."
source "$workshop/shared/tools/hidden-display.sh"
export XDG_CONFIG_HOME="$PWD/config"
export LD_LIBRARY_PATH="$runtime/runtime/usr/lib/x86_64-linux-gnu"
ulimit -c 0
touch hatari.cfg
Xvfb "$DISPLAY" -screen 0 640x400x24 -nolisten tcp -extension GLX > xvfb.log 2>&1 &
xvfb_pid=$!
trap 'kill "$xvfb_pid" 2>/dev/null || true' EXIT
hidden_ready "$number"
"$runtime/runtime/usr/bin/hatari" --configfile "$PWD/hatari.cfg" --tos "$runtime/etos512de.img" \
    --machine st --memsize 4 --monitor mono --sound off --confirm-quit off \
    --zoom 1 --statusbar off --drive-led off --mousewarp off --fastfdc on \
    --printer "$PWD/printer.out" --rs232-in /dev/null --rs232-out "$PWD/plotter.out" \
    --fast-forward "${ATARI_FAST_FORWARD:-off}" --harddrive "$guest" --auto "C:\\GFADRAFT\\$program"
