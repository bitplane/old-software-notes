# act.sh ACTION...  c:x,y click  r:x,y right click  m:x,y move  k:key  t:text  s:secs
#   d:x1,y1,x2,y2[,button] drag   dn:x,y[,button] press and hold  up:[button]  shot:name  w  (list windows)
. "$(dirname "$0")/env.sh"
cd $W
mv_(){ xdotool mousemove --sync "$1" "$2" 2>/dev/null & local p=$!; sleep .25; kill $p 2>/dev/null; wait $p 2>/dev/null; }
for a in "$@"; do k=${a%%:*}; v=${a#*:}; IFS=, read -r x y x2 y2 b <<<"$v"
case $k in
 c) mv_ $x $y; xdotool mousedown 1; sleep .08; xdotool mouseup 1;;
 r) mv_ $x $y; xdotool mousedown 3; sleep .08; xdotool mouseup 3;;
 m) mv_ $x $y;;
 k) xdotool key --delay 60 "$v";;
 t) xdotool type --delay 40 "$v";;
 s) sleep "$v";;
 d) mv_ $x $y; xdotool mousedown ${b:-1}; sleep .2; for i in 1 2 3 4 5 6 7 8; do xdotool mousemove $((x+(x2-x)*i/8)) $((y+(y2-y)*i/8)); sleep .06; done; sleep .2; xdotool mouseup ${b:-1};;
 dn) mv_ $x $y; xdotool mousedown ${x2:-1};;
 up) xdotool mouseup ${v:-1};;
 shot) import -window root shots/$v.png;;
 w) for i in $(xdotool search --onlyvisible --name . 2>/dev/null); do echo "$i $(xdotool getwindowname $i) $(xdotool getwindowgeometry $i | tr '\n' ' ')"; done;;
esac; sleep .15; done
