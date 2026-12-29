#!/bin/bash
# Drive TurboDraw: tools/box bash .../d.sh CMD ...
#   key K | type TEXT | at X Y | p X Y (left click) | r X Y (right click) | click 1|3 | shot NAME | sleep S | stop | stopx
# X Y are program pixels (0..639, 0..349) from the top left of the EGA screen.
N=${N:-116}; export DISPLAY=:$N
W=${W:-$HOME/work/turbodraw}
OX=${OX:-192}; OY=${OY:-184}    # where the 640x350 DOSBox-X picture sits on the 1024x768 display
at() { xdotool mousemove $((OX+$1)) $((OY+$2)); sleep .25; }
click() { xdotool mousedown $1; sleep .12; xdotool mouseup $1; sleep .45; }
while [ $# -gt 0 ]; do
 case $1 in
  key) xdotool keydown "$2"; sleep .12; xdotool keyup "$2"; sleep .4; shift 2;;
  type) xdotool type --delay 120 "$2"; sleep .4; shift 2;;
  at) at $2 $3; shift 3;;
  p) at $2 $3; click 1; shift 3;;
  r) at $2 $3; click 3; shift 3;;
  click) click $2; shift 2;;
  shot) import -window root -crop 640x350+$OX+$OY +repage "$W/shots/$2.png"; shift 2;;
  sleep) sleep "$2"; shift 2;;
  stop) kill "$(cat "$W/dosbox.pid")" 2>/dev/null; sleep 1; shift;;
  stopx) kill "$(cat "$W/xvfb.pid")" 2>/dev/null; shift;;
  *) echo "bad $1"; exit 2;;
 esac
done
