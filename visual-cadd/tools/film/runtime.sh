#!/bin/bash
# Run the private copy on the assigned hidden X server.
set -euo pipefail
cd -- "$(dirname -- "$0")"
repo=${WORKSHOP:?Set WORKSHOP to the oldcad-data directory.}
display=${FILM_DISPLAY:-:941}
if [[ ! $display =~ ^:94[0-9]$ ]]; then
    echo 'Use the assigned hidden display :940–:949.' >&2
    exit 2
fi
source "$repo/shared/tools/hidden-display.sh"
if xdpyinfo -display "$display" >/dev/null 2>&1; then
    echo "Display $display is already running." >&2
    exit 1
fi
echo "$$" > runtime.pid
Xvfb "$display" -screen 0 1280x900x24 -nolisten tcp -extension GLX > xvfb.log 2>&1 &
xvfb=$!
wm=
app=
cleanup() {
    trap - EXIT
    if [[ -n "$wm" ]]; then kill "$wm" 2>/dev/null || true; fi
    kill "$xvfb" 2>/dev/null || true
    if [[ -n "$app" ]]; then wait "$app" || true; fi
    wait "$xvfb" 2>/dev/null || true
}
trap cleanup EXIT
trap 'exit 130' INT TERM
hidden_ready "${display#:}"
DISPLAY="$display" XDG_CONFIG_HOME="$PWD/config" openbox > openbox.log 2>&1 &
wm=$!
"$repo/programs/visual-cadd/new/notes/run-wine.sh" "$PWD" "${display#:}" "$@" > wine.log 2>&1 &
app=$!
printf 'Openbox: %s\nXvfb: %s\nWine container: %s\n' "$wm" "$xvfb" "$app"
wait "$app"
