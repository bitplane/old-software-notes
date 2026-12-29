#!/usr/bin/env bash
set -euo pipefail

# Usage: start.sh DISPLAY [DOS command ...]
display=${1:?supply an unused hidden display number (not 0 or 1)}
shift
case $display in
    ''|0|1|*[!0-9]*) echo "Refusing display :$display" >&2; exit 1 ;;
esac
scripts=$(cd "$(dirname "$0")" && pwd)
work=${POWER_CADD_WORK:-$HOME/tmp/oc-try-power-cadd}
work=$(cd "$work" && pwd -P)
run=$work/run-$display
if [[ -e /tmp/.X11-unix/X$display || -e /tmp/.X$display-lock ]]; then
    echo "Display :$display is already in use" >&2
    exit 1
fi
mkdir -p "$run" "$work/shots"

unset WAYLAND_DISPLAY WAYLAND_SOCKET
export DISPLAY=:$display SDL_VIDEODRIVER=x11 SDL_AUDIODRIVER=dummy ALSOFT_DRIVERS=null
export DBUS_SESSION_BUS_ADDRESS=unix:path=/nonexistent

nohup Xvfb "$DISPLAY" -screen 0 1280x1024x24 -nolisten tcp -extension GLX </dev/null >"$run/xvfb.log" 2>&1 &
echo "$!" >"$run/xvfb.pid"
for ((attempt=0; attempt<50; attempt++)); do
    if xdpyinfo >/dev/null 2>&1; then
        break
    fi
    sleep .2
done
if ! xdpyinfo >/dev/null 2>&1; then
    echo "Display $DISPLAY is unavailable. See $run/xvfb.log" >&2
    exit 1
fi
if (($# == 0)); then
    set -- 'cd \CAD650' 'procad'
fi
args=(-c "mount c \"$work/c\"" -c 'c:')
for command in "$@"; do
    args+=(-c "$command")
done
nohup dosbox-x -conf "$scripts/dosbox.conf" -fastlaunch -nomenu "${args[@]}" </dev/null >"$run/dosbox.log" 2>&1 &
echo "$!" >"$run/dosbox.pid"
