#!/bin/bash
# tools/box bash .../scripts/drive.sh CMD... Commands, in order:
#  k:KEY tap a host key   t:TEXT type   j:DIR:SEC hold joystick (up down left right fire)   w:SEC wait   warp
#  m:X:Y move light pen to screenshot pixel X,Y   c:X:Y[:BUTTON] move and click   s:NAME screenshot to shots/NAME.png
export DISPLAY=:148; W=${FLEXW:-$HOME/work/flexidraw-c64}; mkdir -p $W/shots
win=$(xdotool search --name 'VICE \(C64SC\)' | tail -1); xdotool windowactivate --sync $win 2>/dev/null; xdotool windowfocus $win
tap(){ xdotool keydown "$1"; sleep 0.12; xdotool keyup "$1"; sleep 0.18; }
jk(){ case $1 in up) echo KP_Divide;; down) echo KP_Multiply;; left) echo KP_Subtract;; right) echo KP_Add;; fire) echo KP_Enter;; esac; }
for a in "$@"; do case $a in
  k:*) tap "${a#k:}";;
  t:*) s=${a#t:}; for ((i=0;i<${#s};i++)); do c=${s:i:1}; case $c in ' ') c=space;; .) c=period;; -) c=minus;; +) c=plus;; :) c=colon;; esac; tap $c; done;;
  j:*) IFS=: read -r _ dir sec <<<"$a"; ks=(); for d in ${dir//+/ }; do ks+=($(jk $d)); done
       for x in "${ks[@]}"; do xdotool keydown $x; done; sleep ${sec:-0.1}; for x in "${ks[@]}"; do xdotool keyup $x; done; sleep 0.2;;
  m:*) IFS=: read -r _ x y <<<"$a"; xdotool mousemove --window $win $x $y; sleep 0.3;;
  c:*) IFS=: read -r _ x y b <<<"$a"; xdotool mousemove --window $win $x $y; sleep 0.4; xdotool mousedown ${b:-1}; sleep 0.3; xdotool mouseup ${b:-1}; sleep 0.4;;
  d:*) IFS=: read -r _ x1 y1 x2 y2 <<<"$a"; xdotool mousemove --window $win $x1 $y1; sleep 0.5; xdotool mousedown 1; sleep 0.4
       for i in $(seq 1 40); do xdotool mousemove --window $win $((x1+(x2-x1)*i/40)) $((y1+(y2-y1)*i/40)); sleep 0.08; done; sleep 0.4; xdotool mouseup 1; sleep 0.5;;
  w:*) sleep ${a#w:};;
  warp) xdotool keydown Alt_L key w keyup Alt_L; sleep 0.3;;
  s:*) import -window $win -crop 720x544+0+0 +repage $W/shots/${a#s:}.png;;
esac; done
