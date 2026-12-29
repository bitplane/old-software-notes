#!/usr/bin/env bash
# Inside tools/box:  bash drive.sh item ...
#  @Keysym = key held 0.15 s    t:text = type only     sN = sleep N     shot:NAME = screenshot to shots/NAME.png
#  to:X,Y = move pointer to window X,Y   rel:DX,DY = relative move   click / rclick = button held 0.2 s
#  anything else = type it, then Return
W=$HOME/tmp/oc-learn-ai-cad; export DISPLAY=:${N:-183}
w=$(timeout 3 xdotool search --onlyvisible --name PC98 | tail -1); [ -n "$w" ] || { echo "no emulator window" >&2; exit 1; }
timeout 3 xdotool windowfocus "$w" 2>/dev/null
key() { timeout 3 xdotool keydown "$1"; sleep 0.15; timeout 3 xdotool keyup "$1"; }
for i in "$@"; do
  case $i in
    @*) key "${i#@}" ;;
    t:*) timeout 20 xdotool type --delay 90 -- "${i#t:}" ;;
    shot:*) timeout 8 import -window "$w" "$W/shots/${i#shot:}.png" ;;
    s[0-9]*) sleep "${i#s}" ;;
    to:*) p=${i#to:}; timeout 3 xdotool mousemove --window "$w" ${p%,*} ${p#*,} ;;
    home) for n in $(seq 20); do timeout 3 xdotool mousemove_relative -- -50 -40; sleep 0.04; done ;;
    step:*) p=${i#step:}; dx=${p%,*}; dy=${p#*,}
      while [ $dx -ne 0 ] || [ $dy -ne 0 ]; do a=$dx; b=$dy; (( a>8 )) && a=8; (( a<-8 )) && a=-8; (( b>8 )) && b=8; (( b<-8 )) && b=-8
        timeout 3 xdotool mousemove_relative -- $a $b; sleep 0.08; dx=$((dx-a)); dy=$((dy-b)); done ;;
    go:*) p=${i#go:}; timeout 40 python3 "$W/scripts/goto.py" "$w" ${p%,*} ${p#*,} >>"$W/goto.log" 2>&1 ;;
    rel:*) p=${i#rel:}; timeout 3 xdotool mousemove_relative -- ${p%,*} ${p#*,} ;;
    click) timeout 3 xdotool mousedown 1; sleep 0.2; timeout 3 xdotool mouseup 1 ;;
    rclick) timeout 3 xdotool mousedown 3; sleep 0.2; timeout 3 xdotool mouseup 3 ;;
    *) timeout 20 xdotool type --delay 90 -- "$i"; sleep 0.1; key Return ;;
  esac
  sleep 0.3
done
