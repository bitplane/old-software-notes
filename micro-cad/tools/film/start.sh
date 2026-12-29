#!/bin/bash
# tools/box bash start.sh [capture]   DOSBox-X on hidden display :298, C: = B/c. "capture" records AVI in emulated time.
W=${W:?set W to the workshop}
B=~/work/micro-cad
D=298
RUN="MICROCAD.EXE $3"; [ "$1" = capture ] && RUN="DX-CAPTURE /V MICROCAD.EXE $3"
CDIR=${2:-c}
source "$W/shared/tools/hidden-display.sh"
if ! xdpyinfo -display ":$D" >/dev/null 2>&1; then
  setsid Xvfb ":$D" -screen 0 800x600x24 -nolisten tcp >"$B/xvfb.log" 2>&1 </dev/null & echo $! > "$B/xvfb.pid"
fi
hidden_ready "$D" || exit 1
cat > "$B/dosbox.conf" <<CONF
[sdl]
output=surface
autolock=false
mouse_emulation=always
sensitivity=100
waitonerror=false
[dosbox]
machine=svga_s3
memsize=16
quit warning=false
captures=$B/cap
[cpu]
cycles=fixed 20000
[mixer]
nosound=true
[autoexec]
mount c $B/$CDIR
c:
$RUN
CONF
setsid timeout 1500 "$W/tools/sandbox" --display "$D" "$B" -- dosbox-x -conf "$B/dosbox.conf" -nomenu >"$B/dosbox.log" 2>&1 </dev/null & echo $! > "$B/dosbox.pid"
