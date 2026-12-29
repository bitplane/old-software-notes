#!/bin/bash
# d.sh SHOT [actions...]   actions: c:X,Y (click)  r:X,Y (right)  dc:X,Y  m:X,Y (move)  k:KEY  t:TEXT  s:SECONDS  drag:X1,Y1,X2,Y2  snap:NAME
export DISPLAY=:175; cd $HOME/work/minicad
shot=$1; shift
for a in "$@"; do
  v=${a#*:}
  case $a in
    c:*) xdotool mousemove ${v%,*} ${v#*,}; sleep 0.4; xdotool mousedown 1; sleep 0.2; xdotool mouseup 1; sleep 1.5;;
    r:*) xdotool mousemove ${v%,*} ${v#*,}; sleep 0.4; xdotool mousedown 3; sleep 0.2; xdotool mouseup 3; sleep 1.5;;
    dc:*) xdotool mousemove ${v%,*} ${v#*,}; sleep 0.4; xdotool click --repeat 2 --delay 120 1; sleep 2;;
    m:*) xdotool mousemove ${v%,*} ${v#*,}; sleep 1;;
    k:*) xdotool key --delay 120 $v; sleep 1.2;;
    t:*) xdotool type --delay 80 -- "$v"; sleep 0.8;;
    s:*) sleep $v;;
    drag:*) IFS=, read x1 y1 x2 y2 <<<"$v"; xdotool mousemove $x1 $y1; sleep 0.4; xdotool mousedown 1; sleep 0.4; xdotool mousemove $(( (x1+x2)/2 )) $(( (y1+y2)/2 )); sleep 0.3; xdotool mousemove $x2 $y2; sleep 0.5; xdotool mouseup 1; sleep 1.5;;
    snap:*) import -window root shots/$v.png;;
  esac
done
sleep 1
[ "$shot" != - ] && import -window root shots/$shot.png
