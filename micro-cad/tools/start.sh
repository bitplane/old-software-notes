#!/bin/bash
# Run inside the box:  tools/box bash <workshop>/programs/micro-cad/new/notes/tools/start.sh
# DOSBox-X on a hidden display; C: = $B/c (MICROCAD.EXE and MICROCAD.DOC must both be there).
W=${W:-$(cd "$(dirname "$(readlink -f "$0")")/../../../../.." && pwd)}
B=${B:-$HOME/tmp/oc-try-micro-cad}
D=${D:-117}
ARGS=${ARGS:-}   # e.g. ARGS="/OUT.PRT =OUT.DXF": print-to-file and export names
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
[cpu]
cycles=${CYCLES:-fixed 20000}
[mixer]
nosound=true
[autoexec]
mount c $B/c
c:
MICROCAD.EXE $ARGS
CONF
setsid "$W/tools/sandbox" --display "$D" "$B" -- dosbox-x -conf "$B/dosbox.conf" -nomenu >"$B/dosbox.log" 2>&1 </dev/null & echo $! > "$B/dosbox.pid"
