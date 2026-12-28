#!/bin/sh
# ui.sh CMD ... - drive the hidden display (see env.sh).
#   ui.sh shot NAME          screenshot to $WORK/shots/NAME.png
#   ui.sh click X Y [BTN]    move and click at screen point X,Y
#   ui.sh dclick X Y
#   ui.sh drag X1 Y1 X2 Y2
#   ui.sh key KEY...         xdotool key names (Tab, Return, alt+f, ...)
#   ui.sh type TEXT
. "$(dirname "$(readlink -f "$0")")/env.sh"
c=$1; shift
case $c in
 shot) import -window root "$WORK/shots/$1.png" && echo "$WORK/shots/$1.png";;
 click) xdotool mousemove --sync "$1" "$2"; sleep .15; xdotool mousedown "${3:-1}"; sleep .08; xdotool mouseup "${3:-1}"; sleep .5;;
 dclick) xdotool mousemove --sync "$1" "$2"; sleep .15; xdotool click --repeat 2 --delay 100 1; sleep .5;;
 drag) xdotool mousemove --sync "$1" "$2"; sleep .15; xdotool mousedown 1; sleep .1; xdotool mousemove --sync "$3" "$4"; sleep .2; xdotool mouseup 1; sleep .5;;
 key) xdotool key --delay 120 "$@"; sleep .4;;
 type) xdotool type --delay 80 "$1"; sleep .4;;
 *) sed -n '2,9p' "$0"; exit 1;;
esac
