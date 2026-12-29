#!/bin/bash
# start.sh [wait] : Windows 3.1 in DOSBox-X on a hidden X display, then capture the mouse.
# Settings: OC_W work folder (hd/C = installed Windows + program, floppy = the program disks),
#           OC_DISP display number, OC_WORKSHOP the workshop with shared/tools/hidden-display.sh
W=${OC_W:-$HOME/tmp/oc-try-landscape-3d-btw}
N=${OC_DISP:-2738}
source "${OC_WORKSHOP:?set OC_WORKSHOP}/shared/tools/hidden-display.sh"
export DISPLAY=:$N
if ! xdpyinfo >/dev/null 2>&1; then
  setsid nohup Xvfb :$N -screen 0 1280x960x24 -nolisten tcp -extension GLX > "$W/xvfb.log" 2>&1 &
  echo $! > "$W/xvfb.pid"
fi
hidden_ready "$N" || exit 1
sed "s|@W@|$W|g" "$(dirname "$(readlink -f "$0")")/work.conf" > "$W/work.conf"
mkdir -p "$W/home" "$W/shots"
cd "$W" || exit 1
setsid nohup bash -c '"$0" "$@"; exit $?' "$OC_WORKSHOP/tools/sandbox" --display "$N" "$W" -- dosbox-x -conf "$W/work.conf" -fastlaunch -nomenu > "$W/dosbox.log" 2>&1 &
echo $! > "$W/dosbox.pid"
sleep "${1:-16}"
xdotool mousemove 640 480 click 1
sleep 1
echo "dosbox pid $(cat "$W/dosbox.pid") xvfb pid $(cat "$W/xvfb.pid")"
