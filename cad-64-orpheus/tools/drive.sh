#!/bin/bash
# drive.sh CMD... - run inside tools/box. Commands, in order:
#  k:KEY  tap a host key (xdotool name)   t:TEXT  type text   j:DIR:SEC  hold joystick (up down left right fire upleft...)
#  w:SEC  wait    warp  toggle warp    s:NAME  screenshot to shots/NAME.png (C64 screen only, 720x544)
export DISPLAY=:${D:-142}; W=$HOME/work/cad-64-orpheus
win=$(xdotool search --name 'VICE \(C64SC\)' | tail -1); xdotool windowactivate --sync $win 2>/dev/null; xdotool windowfocus $win
tap(){ xdotool keydown "$1"; sleep 0.16; xdotool keyup "$1"; sleep 0.18; }
jk(){ case $1 in up) echo KP_Divide;; down) echo KP_Multiply;; left) echo KP_Subtract;; right) echo KP_Add;; fire) echo KP_Enter;; esac; }
for a in "$@"; do case $a in
  k:*) tap "${a#k:}";;
  t:*) s=${a#t:}; for ((i=0;i<${#s};i++)); do c=${s:i:1}; case $c in ' ') c=space;; .) c=period;; -) c=minus;; +) c=plus;; :) c=colon;; esac; tap $c; done;;
  j:*) IFS=: read -r _ dir sec <<<"$a"; ks=(); for d in ${dir//+/ }; do ks+=($(jk $d)); done
       for x in "${ks[@]}"; do xdotool keydown $x; done; sleep ${sec:-0.25}; for x in "${ks[@]}"; do xdotool keyup $x; done; sleep 0.2;;
  w:*) sleep ${a#w:};;
  warp) xdotool keydown Alt_L key w keyup Alt_L; sleep 0.3;;
  s:*) import -window $win -crop 720x544+0+0 +repage $W/shots/${a#s:}.png;;
esac; done
