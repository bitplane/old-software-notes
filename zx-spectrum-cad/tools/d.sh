#!/bin/bash
# drive Fuse: d.sh CMD...  k:KEY press, h:KEY hold 0.4s, l:KEY:SECONDS hold, c:K1+K2 chord, t:TEXT, s:SECONDS, p:NAME screenshot (shots/NAME.png, 320x240 Fuse window)
export DISPLAY=:170; W=$HOME/work/zx-spectrum-cad
press() { xdotool keydown "$1"; sleep ${2:-0.12}; xdotool keyup "$1"; sleep 0.15; }
for a in "$@"; do v=${a#*:}; case $a in
  k:*) press "$v";;
  h:*) press "$v" 0.4;;
  l:*) press "${v%:*}" "${v#*:}";;
  c:*) IFS=+ read -ra K <<<"$v"; for x in "${K[@]}"; do xdotool keydown $x; sleep 0.08; done; sleep 0.08; for x in "${K[@]}"; do xdotool keyup $x; done; sleep 0.2;;
  t:*) for ((i=0;i<${#v};i++)); do ch=${v:i:1}; case $ch in " ") ch=space;; .) ch=period;; -) ch=minus;; esac; press "$ch"; done;;
  s:*) sleep "$v";;
  r:*) press F3 0.12; sleep 0.8; press Right; press Return; sleep 1.5;;
  n:*) press F2; sleep 0.6; press Tab; sleep 0.4; for ((i=0;i<${#v};i++)); do ch=${v:i:1}; press "$ch"; done; press period; press s; press z; press x; press Return; sleep 1; mv "$W/aa/$v.szx" "$W/snaps/" ;;
  p:*) import -window root -crop 320x240+160+140 +repage "$W/shots/$v.png";;
esac; done
