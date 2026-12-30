#!/bin/bash
# d.sh CMD... (inside the box): k:KEY t:TEXT n:N:KEY (repeat) w:SEC warp s:NAME (C64 screen) 
export DISPLAY=:150; W=$HOME/work/cadpak-64
win=$(xdotool search --name 'VICE \(C64SC\)' | tail -1); xdotool windowfocus $win
tap(){ xdotool keydown "$1"; sleep ${H:-0.14}; xdotool keyup "$1"; sleep ${G:-0.22}; }
for a in "$@"; do case $a in
 k:*) tap "${a#k:}";;
 n:*) IFS=: read -r _ n k <<<"$a"; for ((j=0;j<n;j++)); do tap $k; done;;
 t:*) s=${a#t:}; for ((i=0;i<${#s};i++)); do c=${s:i:1}; case $c in ' ') c=space;; .) c=period;; ,) c=comma;; -) c=minus;; +) c=plus;; :) c=colon;; =) c=equal;; /) c=slash;; esac; tap $c; done;;
 w:*) sleep ${a#w:};;
 warp) xdotool keydown Alt_L key w keyup Alt_L; sleep 0.3;;
 s:*) import -window $win -crop 720x544+0+0 +repage $W/shots2/${a#s:}.png;;
esac; done
