#!/bin/bash
# click.sh X Y [button 1|3] [double]
. "$(dirname "$0")/env.sh"
xdotool mousemove "$1" "$2"; sleep 0.15
n=1; [ "$4" = double ] && n=2
for i in $(seq $n); do
    xdotool mousedown "${3:-1}"; sleep 0.08; xdotool mouseup "${3:-1}"; sleep 0.08
done
sleep 0.4
