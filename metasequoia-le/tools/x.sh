# in the box: x.sh "c X Y" "k key" "t text" "w secs" "s name" "r x y" "d x y" "m x y" "drag x1 y1 x2 y2" "rdrag ..." "cs x y" (shift-click)
# wakes the program, does the actions, pauses it again
. $(dirname "$0")/env.sh
btn() { xdotool mousemove $2 $3; sleep 0.2; xdotool mousedown $1; sleep 0.15; xdotool mouseup $1; }
dragb() { xdotool mousemove $2 $3; sleep 0.2; xdotool mousedown $1; sleep 0.25; xdotool mousemove $((($2+$4)/2)) $((($3+$5)/2)); sleep 0.25; xdotool mousemove $4 $5; sleep 0.25; xdotool mouseup $1; }
cont; sleep 0.3
for a in "$@"; do set -f; set -- $a; op=$1; shift
 case $op in
  c) btn 1 $1 $2;;
  r) btn 3 $1 $2;;
  cs) xdotool keydown shift; btn 1 $1 $2; xdotool keyup shift;;
  cc) xdotool keydown ctrl; btn 1 $1 $2; xdotool keyup ctrl;;
  d) xdotool mousemove $1 $2 click --repeat 2 --delay 120 1;;
  m) xdotool mousemove $1 $2;;
  drag) dragb 1 "$@";;
  rdrag) dragb 3 "$@";;
  sdrag) xdotool keydown shift; dragb 1 "$@"; xdotool keyup shift;;
  k) xdotool key "$@";;
  t) xdotool type --delay 40 -- "${a#t }";;
  w) sleep $1;;
  s) import -window root $W/shots/$1.png;;
 esac; sleep 0.3
done
sleep 0.4; pause
