. "$(dirname "$0")/env.sh"; export DISPLAY=:$D
for a in "$@"; do
  set -f; set -- $a; set +f
  case $1 in
    c) xdotool mousemove $2 $3; sleep 0.25; xdotool mousedown 1; sleep 0.15; xdotool mouseup 1; sleep 0.8;;
    r) xdotool mousemove $2 $3; sleep 0.25; xdotool mousedown 3; sleep 0.15; xdotool mouseup 3; sleep 0.8;;
    m) xdotool mousemove $2 $3; sleep 0.6;;
    k) shift; xdotool key --delay 200 "$@"; sleep 0.6;;
    t) xdotool type --delay 90 -- "${a#t }"; sleep 0.6;;
    y) xdotool type --delay 90 -- "${a#y }"; sleep 0.3; xdotool key Return; sleep 1;;
    w) sleep $2;;
    s) import -window root $J/sh/$2.png;;
  esac
done
