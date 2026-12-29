#!/bin/bash
# drive.sh CMD... - run inside tools/box. Commands, in order:
#  k:KEY  tap a host key (xdotool name)   t:TEXT  type text   j:DIR:SEC  hold joystick (up down left right fire upleft...)
#  w:SEC  wait    warp  toggle warp    s:NAME  screenshot to shots/NAME.png (C64 screen only, 720x544)
export DISPLAY=:${D:-126}; W=$HOME/work/3d-graphics-drawing-board-c64
win=$(xdotool search --name 'VICE \(C64SC\)' | tail -1); xdotool windowactivate --sync $win 2>/dev/null; xdotool windowfocus $win
tap(){ xdotool keydown "$1"; sleep 0.12; xdotool keyup "$1"; sleep 0.18; }
jk(){ case $1 in up) echo KP_Divide;; down) echo KP_Multiply;; left) echo KP_Subtract;; right) echo KP_Add;; fire) echo KP_Enter;; esac; }
hl(){ import -window $win -crop 720x544+0+0 +repage $W/hl.png; local r=0 c q=""; for y in 107 171 235 299 363; do r=$((r+1)); c=0; for x in 91 211 331 451 571; do c=$((c+1)); q+="%[fx:p{$x,$y}.r>0.9&&p{$x,$y}.g>0.9&&p{$x,$y}.b>0.9?1:0]"; done; done
  local m; m=$(convert $W/hl.png -format "$q" info:); local k; k=${m%%1*}; [ "$k" = "$m" ] && return; echo "$((${#k}/5+1)) $((${#k}%5+1))"; }
px(){ convert $W/hl.png -format "%[fx:p{$1,$2}.r>0.9&&p{$1,$2}.g>0.9&&p{$1,$2}.b>0.9?1:0]" info:; }
mv(){ local k=$(jk $1); xdotool keydown $k; sleep 0.25; xdotool keyup $k; sleep 0.45; }
for a in "$@"; do export DISPLAY; case $a in
  k:*) tap "${a#k:}";;
  t:*) s=${a#t:}; for ((i=0;i<${#s};i++)); do c=${s:i:1}; case $c in ' ') c=space;; .) c=period;; -) c=minus;; +) c=plus;; :) c=colon;; esac; tap $c; done;;
  j:*) IFS=: read -r _ dir sec <<<"$a"; [ $dir = fire ] && { sleep 1.2; sec=${sec:-0.25}; }; ks=(); for d in ${dir//+/ }; do ks+=($(jk $d)); done
       for x in "${ks[@]}"; do xdotool keydown $x; done; sleep ${sec:-0.25}; for x in "${ks[@]}"; do xdotool keyup $x; done; sleep 0.45;;
  K:*) IFS=: read -r _ key sec <<<"$a"; xdotool keydown $key; sleep ${sec:-0.6}; xdotool keyup $key; sleep 0.3;;
  w:*) sleep ${a#w:};;
  warp) xdotool keydown Alt_L key w keyup Alt_L; sleep 0.3;;
  S:*) bash $0 G m:4,1 j:fire w:3 j:fire w:3 "t:${a#S:}" w:1 s:${a#S:}-name k:Return warp w:10 warp w:3 s:${a#S:}-saved;;
  C) bash $0 G m:5,4 j:fire w:1 j:fire w:3;;
  G) for n in 1 2 3 4 5 6; do [ -n "$(hl)" ] && break; sleep 1; [ -n "$(hl)" ] && break
       if [ "$(px 587 109)" = 1 ]; then mv right; else bash $0 j:fire w:0.5 j:right j:fire; export DISPLAY; fi; sleep 2; done;;
  m:*) IFS=, read -r tr tc <<<"${a#m:}"; for n in $(seq 1 30); do read -r r c <<<"$(hl)"; [ -z "$r" ] && { sleep 0.5; continue; }
       if ((r<tr)); then mv down; elif ((r>tr)); then mv up; elif ((c<tc)); then mv right; elif ((c>tc)); then mv left; else break; fi; done; echo "menu at $(hl) (wanted $tr,$tc)";;
  tb:*) n=${a#tb:}; for i in 1 2 3 4 5 6 7 8 9 10 11 12; do mv up; done; for ((i=1;i<n;i++)); do mv down; done;;
  h:*) IFS=: read -r _ dir sec <<<"$a"; xdotool keydown KP_Enter; sleep 1; xdotool keydown $(jk $dir); sleep ${sec:-1}; xdotool keyup $(jk $dir); sleep 0.3; xdotool keyup KP_Enter; sleep 0.3;;
  s:*) import -window $win -crop 720x544+0+0 +repage $W/shots/${a#s:}.png;;
esac; done
