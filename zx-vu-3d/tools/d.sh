#!/bin/bash
# drive Fuse: d.sh CMD...   CMD: k:KEYSYM (press), h:KEYSYM (hold 0.4s), c:KEY1+KEY2 (chord), t:TEXT, s:SECONDS, p:NAME (picture to shots/NAME.png)
W=${W:-$HOME/work/zx-vu-3d}; export DISPLAY=:${D:-156}
press() { xdotool keydown "$1"; sleep ${2:-0.12}; xdotool keyup "$1"; sleep 0.15; }
for a in "$@"; do v=${a#*:}; case $a in
  k:*) press "$v";;
  h:*) press "$v" 0.4;;
  c:*) IFS=+ read -ra K <<<"$v"; for x in "${K[@]}"; do xdotool keydown $x; sleep 0.08; done; sleep 0.08; for x in "${K[@]}"; do xdotool keyup $x; done; sleep 0.2;;
  r:*) n=${v#*\*}; for ((i=0;i<n;i++)); do press "${v%\**}" 0.08; done;;
  t:*) for ((i=0;i<${#v};i++)); do ch=${v:i:1}; case "$ch" in " ") ch=space;; .) ch=period;; -) ch=minus;; esac; press "$ch"; done;;
  s:*) sleep "$v";;
  p:*) import -window root "$W/shots/$v.png";;
esac; done
