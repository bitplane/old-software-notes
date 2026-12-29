# shell functions for driving; source after env.sh
export DISPLAY=:$D
c(){ xdotool mousemove $1 $2; sleep 0.3; xdotool mousedown 1; sleep 0.15; xdotool mouseup 1; sleep ${3:-0.8}; }
r(){ xdotool mousemove $1 $2; sleep 0.3; xdotool mousedown 3; sleep 0.15; xdotool mouseup 3; sleep ${3:-0.8}; }
y(){ xdotool type --delay 90 -- "$1"; sleep 0.3; xdotool key Return; sleep ${2:-0.9}; }
t(){ xdotool type --delay 90 -- "$1"; sleep 0.5; }
k(){ xdotool key --delay 150 "$@"; sleep 0.7; }
s(){ import -window root $J/shot_$1.png; }
# sheet NAME a b c d : montage of shots, two across, half size
sheet(){ n=$1; shift; f=""; for i in "$@"; do f="$f $J/shot_$i.png"; done; montage -label %t -pointsize 14 $f -tile 2x -geometry 640x480+2+2 $J/$n.png; }
