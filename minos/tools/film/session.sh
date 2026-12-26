#!/bin/bash
# Run MINOS on a private Xvfb display. Leave this launcher running during capture.
set -euo pipefail

export DISPLAY=${1:?Give the assigned hidden display}
[[ $DISPLAY =~ ^:87[0-9]$ ]]
number=${DISPLAY#:}
[[ ! -e /tmp/.X${number}-lock && ! -S /tmp/.X11-unix/X${number} ]]
export WINEPREFIX=$(realpath "${2:?Give the private Wine prefix}")
logs=$(realpath "${3:?Give the session log directory}")
export WINEDEBUG=-all WINEDLLOVERRIDES='winemenubuilder.exe=d;mscoree=d;mshtml=d'
unset WAYLAND_DISPLAY WAYLAND_SOCKET

Xvfb "$DISPLAY" -screen 0 1152x864x24 -nolisten tcp -extension GLX >"$logs/xvfb.log" 2>&1 &
xvfb=$!
cleanup() {
    if [[ -n ${minos:-} ]]; then kill "$minos" 2>/dev/null || true; fi
    if [[ -n ${wm:-} ]]; then kill "$wm" 2>/dev/null || true; fi
    kill "$xvfb" 2>/dev/null || true
    wait
}
trap cleanup EXIT
trap 'exit 0' INT TERM
for _ in {1..40}; do
    if xset q >/dev/null 2>&1; then break; fi
    sleep .1
done
xset q >/dev/null
openbox --sm-disable >"$logs/openbox.log" 2>&1 &
wm=$!
sleep .6
cd "$WINEPREFIX/drive_c/Program Files/Minos"
wine start /wait /d 'C:\Program Files\Minos' mfw.exe >"$logs/wine.log" 2>&1 &
minos=$!
wait "$minos"
# Keep the display available for fresh readback sessions until interrupted.
wait "$xvfb"
