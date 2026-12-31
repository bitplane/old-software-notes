#!/bin/bash
# usage: start.sh [2|1992|none]   DOSBox-X + Windows 3.1 on a hidden display; C: = $B/c, D: = $B/cdd
#   B = work folder (default ~/work/floorplan-plus), DISP = X display number (default 2730),
#   W = workshop folder holding shared/tools/hidden-display.sh
B=${B:-~/work/floorplan-plus}
W=${W:-$(cd "$(dirname "$(readlink -f "$0")")/../../../../.." && pwd)}
DISP=${DISP:-2730}
source "$W/shared/tools/hidden-display.sh"
if ! xdpyinfo -display ":$DISP" >/dev/null 2>&1; then
  Xvfb ":$DISP" -screen 0 1280x1024x24 -nolisten tcp >/dev/null 2>&1 & echo $! > "$B/xvfb.pid"
fi
hidden_ready "$DISP" || exit 1
case ${1:-2} in
  2) RUN='win C:\FP2\FP2WIN.EXE' ;;
  1992) RUN='win C:\FPWIN\FPWIN.EXE' ;;
  *) RUN='win' ;;
esac
{ printf '[sdl]\nautolock=true\nmouse_emulation=always\nsensitivity=100\noutput=surface\n'
  printf '[dosbox]\nmachine=svga_s3\nmemsize=32\nquit warning=false\n[cpu]\ncore=normal\ncputype=486\ncycles=fixed 60000\n'
  printf '[mixer]\nnosound=true\n[autoexec]\nmount c %s\nmount d %s\nc:\n' "$B/c" "$B/cdd"
  printf '%s\n' 'set PATH=C:\WINDOWS;%PATH%' "$RUN"; } > "$B/dosbox.conf"
cd "$B" && DISPLAY=":$DISP" setsid dosbox-x -conf "$B/dosbox.conf" -nomenu >"$B/dosbox.log" 2>&1 < /dev/null &
echo $! > "$B/dosbox.pid"
