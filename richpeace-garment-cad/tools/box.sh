# in the box: box.sh x1 y1 x2 y2  -> rubber-band drag
export DISPLAY=:112
xdotool mousemove $1 $2; sleep 0.3; xdotool mousedown 1; sleep 0.3; xdotool mousemove $(( ($1+$3)/2 )) $(( ($2+$4)/2 )); sleep 0.2; xdotool mousemove $3 $4; sleep 0.3; xdotool mouseup 1; sleep 1
