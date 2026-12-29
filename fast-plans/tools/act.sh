# run in the box: act.sh NAME 'xdotool args' ['xdotool args' ...]  - do each step, then screenshot shots/NAME.png
W=$(dirname "$(dirname "$(readlink -f "$0")")"); export DISPLAY=:119
n=$1; shift
for a in "$@"; do xdotool $a; sleep 0.8; done
sleep 1; import -window root "$W/shots/$n.png"
