# drive it: x.sh "c X Y" "r X Y" "d X Y" "m X Y" "k KEY" "t TEXT" "y COMMAND" "w SEC" "s NAME"
# c left click, r right click, d double click, m move, k key, t type, y type a command and Enter, s screenshot to $J/NAME.png
. "$(dirname "$0")/env.sh"
export DISPLAY=:$D
for a in "$@"; do
  set -f; set -- $a; set +f
  case $1 in
    c) xdotool mousemove $2 $3; sleep 0.3; xdotool mousedown 1; sleep 0.2; xdotool mouseup 1; sleep 1;;
    r) xdotool mousemove $2 $3; sleep 0.3; xdotool mousedown 3; sleep 0.2; xdotool mouseup 3; sleep 1;;
    d) xdotool mousemove $2 $3 click --repeat 2 --delay 150 1; sleep 2;;
    m) xdotool mousemove $2 $3; sleep 0.8;;
    k) shift; xdotool key --delay 200 "$@"; sleep 0.8;;
    t) xdotool type --delay 120 -- "${a#t }"; sleep 0.8;;
    y) xdotool type --delay 120 -- "${a#y }"; sleep 0.4; xdotool key Return; sleep 1.2;;
    w) sleep $2;;
    s) import -window root $J/$2.png;;
  esac
done
