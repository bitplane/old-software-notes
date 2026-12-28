#!/bin/sh
# ui.sh CMD ... - drive the hidden display (see env.sh).
#   ui.sh shot NAME          screenshot to $WORK/shots/NAME.png
#   ui.sh click X Y [BTN]    move and click at screen point X,Y
#   ui.sh dclick X Y
#   ui.sh key KEY...         xdotool key names (Tab, Return, alt+f, ...)
#   ui.sh type TEXT
#   -- for DOSBox-X with Windows 3.1 (the mouse is captured, so moves are relative) --
#   ui.sh go X Y             move the Windows pointer to screen point X,Y (window at 0,0)
#   ui.sh pclick X Y [BTN]   go there and click
#   ui.sh pdclick X Y        go there and double-click
. "$(dirname "$(readlink -f "$0")")/env.sh"
c=$1; shift
case $c in
 shot) w=root    # DOSBox-X: just its window, so picture points are Windows points
       if [ -f "$WORK/dosbox.pid" ] && kill -0 "$(cat "$WORK/dosbox.pid")" 2>/dev/null; then w=$(xdotool search --onlyvisible --name DOSBox | tail -1); fi
       import -window "$w" "$WORK/shots/$1.png" && echo "$WORK/shots/$1.png";;
 click) xdotool mousemove "$1" "$2"; sleep .15; xdotool mousedown "${3:-1}"; sleep .08; xdotool mouseup "${3:-1}"; sleep .4;;
 dclick) xdotool mousemove "$1" "$2"; sleep .15; xdotool click --repeat 2 --delay 100 1; sleep .4;;
 key) xdotool key --delay 120 "$@"; sleep .3;;
 type) xdotool type --delay 80 -- "$1"; sleep .3;;
 go) # many small moves: one big relative move is lost
   for _ in $(seq 22); do xdotool mousemove_relative -- -50 -50; sleep .012; done; sleep .1
   x=$1; y=$2
   while [ "$x" -gt 0 ] || [ "$y" -gt 0 ]; do
     sx=$(( x > 25 ? 25 : x )); sy=$(( y > 25 ? 25 : y ))
     xdotool mousemove_relative -- "$sx" "$sy"; sleep .012; x=$(( x - sx )); y=$(( y - sy ))
   done; sleep .3;;
 pclick) "$0" go "$1" "$2"; xdotool mousedown "${3:-1}"; sleep .08; xdotool mouseup "${3:-1}"; sleep .5;;
 pdclick) "$0" go "$1" "$2"; xdotool mousedown 1; sleep .08; xdotool mouseup 1; sleep .12; xdotool mousedown 1; sleep .08; xdotool mouseup 1; sleep .8;;
 *) sed -n '2,14p' "$0"; exit 1;;
esac
