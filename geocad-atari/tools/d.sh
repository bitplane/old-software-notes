#!/bin/bash
# tools/box bash d.sh STEP...   c:X,Y click, m:X,Y move, k:KEY, t:TEXT, w:SEC, s:NAME screenshot, p pointer, dc:X,Y double-click
W=${W:-$HOME/work/geocad-atari}; N=${N:-127}
S=$(dirname "$(readlink -f "$0")")
drv() { python3 -I $S/drive.py $W :$N --desktop "$@"; }
for a in "$@"; do v=${a#*:}; case $a in
    c:*) drv click ${v%,*} ${v#*,}; sleep .5;;
    dc:*) drv move ${v%,*} ${v#*,}; DISPLAY=:$N xdotool mousedown 1 sleep .08 mouseup 1 sleep .08 mousedown 1 sleep .08 mouseup 1; sleep 1;;
    m:*) drv move ${v%,*} ${v#*,}; sleep .5;;
    k:*) DISPLAY=:$N xdotool key --delay 80 $v; sleep .5;;
    t:*) DISPLAY=:$N xdotool type --delay 80 -- "$v"; sleep .5;;
    w:*) sleep $v;;
    s:*) import -display :$N -window root $W/shots/$v.png;;
    p) drv pos;;
    down) DISPLAY=:$N xdotool mousedown 1; sleep .5;;
    up) DISPLAY=:$N xdotool mouseup 1; sleep 1;;
    ff:*) drv ctl "hatari-option --fast-forward $v";;
esac; done
