# act.sh SHOT ACTION... : coordinates are those of the 640x480 Mac screen (= the cropped screenshot).
#   c:X,Y click  dc:X,Y  m:X,Y  drag:X1,Y1,X2,Y2  menu:X1,Y1,X2,Y2  down:X,Y up  k:KEYS  t:TEXT  cmd:K (Mac Command)  opt:ACTION  s:SECONDS  shot:NAME
. $HOME/work/mac-two/scripts/lib.sh
resume
geom
mv_() { xdotool mousemove $(($1+OX)) $(($2+OY)); sleep 0.3; }
down() { xdotool mousedown 1; sleep 0.25; }
up() { xdotool mouseup 1; sleep 0.25; }
shot=$1; shift; sleep 1
geom; [ -n "$W" ] && xdotool windowactivate $W 2>/dev/null
for a in "$@"; do v=${a#*:}; IFS=, read -r x y x2 y2 <<<"$v"
 case $a in
  c:*) mv_ $x $y; down; up;;
  dc:*) mv_ $x $y; xdotool mousedown 1; sleep 0.08; xdotool mouseup 1; sleep 0.08; xdotool mousedown 1; sleep 0.08; xdotool mouseup 1;;
  m:*) mv_ $x $y;;
  drag:*) mv_ $x $y; down; mv_ $(( (x+x2)/2 )) $(( (y+y2)/2 )); mv_ $x2 $y2; sleep 0.3; up;;
  menu:*) mv_ $x $y; down; mv_ $x $((y+18)); mv_ $x2 $y2; sleep 0.3; up;;
  hold:*) mv_ $x $y; down; mv_ $x $((y+18)); mv_ ${x2:-$x} ${y2:-$((y+18))}; sleep 0.3;;
  down:*) mv_ $x $y; down;;
  up) up;;
  k:*) xdotool key --delay 120 $v;;
  kd:*) xdotool keydown $v; sleep 0.2;;
  ku:*) xdotool keyup $v; sleep 0.2;;
  cmd:*) xdotool keydown Alt_L; sleep 0.2; xdotool key $v; sleep 0.2; xdotool keyup Alt_L;;
  t:*) xdotool type --delay 100 -- "$v";;
  s:*) sleep $v;;
  shot:*) grab $v;;
 esac; sleep 0.3
done
sleep 0.5; grab $shot
pause
