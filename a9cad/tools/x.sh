# drive: tools/box bash x.sh "c X Y" "d X Y" "k ctrl+s" "t text" "w 2" "s name" "drag X1 Y1 X2 Y2" "m X Y" "r X Y"
export DISPLAY=:110; cd ~/work/a9cad
for a in "$@"; do
  set -- $a; op=$1; shift
  case $op in
    c) xdotool mousemove $1 $2; sleep 0.2; xdotool click 1;;
    d) xdotool mousemove $1 $2; sleep 0.2; xdotool click --repeat 2 --delay 80 1;;
    r) xdotool mousemove $1 $2; sleep 0.2; xdotool click 3;;
    m) xdotool mousemove $1 $2;;
    k) xdotool key --delay 60 "$@";;
    t) xdotool type --delay 50 "${a#t }";;
    w) sleep $1;;
    s) import -window root shots/$1.png;;
    drag) xdotool mousemove $1 $2 mousedown 1 mousemove $((($1+$3)/2)) $((($2+$4)/2)) mousemove $3 $4 mouseup 1;;
  esac
  sleep 0.3
done
