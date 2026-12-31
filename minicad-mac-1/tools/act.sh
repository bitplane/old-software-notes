# act.sh SHOT ACTION... : coordinates are those of the 640x480 Mac screen (= the cropped screenshot).
#   c:X,Y click  dc:X,Y double  m:X,Y move  drag:X1,Y1,X2,Y2  menu:X1,Y1,X2,Y2 (press title, release on item)  hold:X1,Y1,X2,Y2 (stays down)
#   mi:TITLEX,ITEM (menu item by number, separators count)  ms:TITLEX,ITEM,SUBX,SUBITEM  mo:TITLEX,SHOT (picture of an open menu)
#   down:X,Y  up  k:KEYS  t:TEXT  cmd:K (Mac Command)  opt: kd:Super_L  s:SECONDS  shot:NAME
. $HOME/work/minicad-mac-1/scripts/lib.sh
resume
geom
mv_() { xdotool mousemove $(($1+OX)) $(($2+OY)); sleep 0.25; }
down() { xdotool mousedown 1; sleep 0.25; }
up() { xdotool mouseup 1; sleep 0.25; }
shot=$1; shift; sleep 0.5
WIN=$(xdotool search --name "Basilisk II" 2>/dev/null | tail -1); [ -n "$WIN" ] && xdotool windowactivate $WIN 2>/dev/null
for a in "$@"; do v=${a#*:}; IFS=, read -r x y x2 y2 <<<"$v"
 case $a in
  c:*) mv_ $x $y; down; up;;
  dbl:*) mv_ $x $y; xdotool click --repeat 2 --delay 200 1;;
  dc:*) mv_ $x $y; xdotool mousedown 1; sleep 0.08; xdotool mouseup 1; sleep 0.08; xdotool mousedown 1; sleep 0.08; xdotool mouseup 1;;
  m:*) mv_ $x $y;;
  drag:*) mv_ $x $y; down; mv_ $(( (x+x2)/2 )) $(( (y+y2)/2 )); mv_ $x2 $y2; sleep 0.3; up;;
  menu:*) mv_ $x $y; down; mv_ $x $((y+18)); mv_ $x2 $y2; sleep 0.3; up;;
  hold:*) mv_ $x $y; down; mv_ $x $((y+18)); mv_ ${x2:-$x} ${y2:-$((y+18))}; sleep 0.3;;
  down:*) mv_ $x $y; down;;
  up) up;;
  mi:*) mv_ $x 9; down; mv_ $x 26; mv_ $x $((12+16*y)); mv_ $((x+3)) $((12+16*y)); sleep 0.8; mv_ $x $((12+16*y)); sleep 0.3; up;;
  ms:*) mv_ $x 9; down; mv_ $x 26; mv_ $x $((12+16*y)); mv_ $((x+3)) $((12+16*y)); sleep 1.2; mv_ $x $((12+16*y)); sleep 0.6; mv_ $x2 $((12+16*y)); sleep 0.3; mv_ $x2 $((12+16*y+16*(y2-1))); sleep 0.4; up;;
  mo:*) mv_ $x 9; down; mv_ $x 26; sleep 0.6; grab ${y:-menu}; mv_ 500 400; up;;
  k:*) xdotool key --delay 120 $v;;
  kd:*) xdotool keydown $v; sleep 0.2;;
  ku:*) xdotool keyup $v; sleep 0.2;;
  cmd:*) xdotool keydown Alt_L; sleep 0.2; xdotool key $v; sleep 0.2; xdotool keyup Alt_L;;
  t:*) xdotool type --delay 100 -- "$v";;
  s:*) sleep $v;;
  shot:*) grab $v;;
 esac; sleep 0.25
done
sleep 0.5; [ "$shot" = - ] || grab $shot
pause
