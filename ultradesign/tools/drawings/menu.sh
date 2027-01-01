# menu.sh SHOT X1 Y1 [X2 Y2 ...] : hold right button from X1,Y1 through the points, picture, release at the last
J=~/work/ultradesign; export DISPLAY=:479; shot=$1; shift
xdotool mousemove $1 $2; sleep .3; xdotool mousedown 3; sleep .6; shift 2
while [ $# -ge 2 ]; do xdotool mousemove $1 $2; sleep .6; shift 2; done
import -window root $J/amiga/shots/$shot.png; sleep .3; xdotool mouseup 3; sleep 1
