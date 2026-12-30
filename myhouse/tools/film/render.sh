#!/bin/bash
# in the box: render.sh TAKE [--plan]
W=$(dirname "$(dirname "$(readlink -f "$0")")")
timeout 2400 nice -n 10 python3 -I $W/t/render.py $W/take/$1 $W/voice $W/film/myhouse.mp4 $2
echo "EXIT $?"
