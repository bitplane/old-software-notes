#!/bin/bash
# Run inside the box:  drive.sh ACTION...       Coordinates are PROGRAM pixels (640x480 screen).
# OX,OY = where the program screen sits on the X screen (DOSBox-X window, no autolock).
#   i:NAME[,r]   click an icon by name (right button with ,r)
#   p:X,Y  put pointer      c / r  left / right click (held)      h:SEC / H:SEC  hold left / right for SEC
#   g:X1,Y1,X2,Y2[,3]  drag (left, or right with 3)      d / u  left down / up     D / U  right down / up
#   k:KEY  xdotool key      t:TEXT  type      w:SEC  wait
#   s:NAME  save the program screen to $B/shots/NAME.png
export DISPLAY=:${D:-117}
B=${B:-$HOME/tmp/oc-try-micro-cad}
OX=${OX:-80}; OY=${OY:-100}
# icons: two columns, 16 rows (x=12 or 44, y=12+30*row)
declare -A IC=(
 [line]=12,0 [hv]=44,0
 [circle]=12,1 [rect]=44,1
 [cube]=12,2 [text]=44,2
 [fill]=12,3 [pattern]=44,3
 [linetype]=12,4 [semi]=44,4
 [clone]=12,5 [move]=44,5
 [erase]=12,6 [find]=44,6
 [color0]=12,7 [color1]=44,7
 [color2]=12,8 [color3]=44,8
 [grid]=12,9 [overlay]=44,9
 [spin]=12,10 [tilt]=44,10
 [roll]=12,11 [normal]=44,11
 [persp]=12,12 [zoom]=44,12
 [windows]=12,13 [axis]=44,13
 [print]=12,14 [portfolio]=44,14
 [info]=12,15 [dos]=44,15 )
pos(){ xdotool mousemove $(( $1 + OX )) $(( $2 + OY )); sleep .35; }
hold(){ xdotool mousedown $1; sleep $2; xdotool mouseup $1; sleep .4; }
for a in "$@"; do
  case $a in
    i:*) n=${a#i:}; b=1; [[ $n == *,r ]] && { b=3; n=${n%,r}; }
         v=${IC[$n]}; [ -n "$v" ] || { echo "no icon $n"; exit 1; }
         pos ${v%,*} $(( 12 + 30*${v#*,} )); hold $b .25;;
    p:*) p=${a#p:}; pos "${p%,*}" "${p#*,}";;
    c) hold 1 .25;;
    r) hold 3 .25;;
    h:*) hold 1 "${a#h:}";;
    H:*) hold 3 "${a#H:}";;
    g:*) IFS=, read x1 y1 x2 y2 b <<<"${a#g:}"; b=${b:-1}; pos $x1 $y1; xdotool mousedown $b; sleep .3; pos $(( (x1+x2)/2 )) $(( (y1+y2)/2 )); pos $x2 $y2; xdotool mouseup $b; sleep .5;;
    d) xdotool mousedown 1; sleep .4;;
    u) xdotool mouseup 1; sleep .5;;
    D) xdotool mousedown 3; sleep .4;;
    U) xdotool mouseup 3; sleep .5;;
    k:*) xdotool key "${a#k:}"; sleep .3;;
    t:*) xdotool type --delay 120 "${a#t:}"; sleep .5;;
    w:*) sleep "${a#w:}";;
    s:*) import -window root -crop 640x480+$OX+$OY +repage "$B/shots/${a#s:}.png";;
  esac
done
