#!/bin/bash
# drag.sh X1 Y1 X2 Y2
. "$(dirname "$0")/env.sh"
xdotool mousemove "$1" "$2"; sleep 0.2; xdotool mousedown 1; sleep 0.2
xdotool mousemove $(( ($1+$3)/2 )) $(( ($2+$4)/2 )); sleep 0.2
xdotool mousemove "$3" "$4"; sleep 0.2; xdotool mouseup 1; sleep 0.4
