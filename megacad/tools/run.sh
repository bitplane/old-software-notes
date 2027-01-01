#!/bin/bash
# in the box: bash start.sh; bash fine/start.sh [PROG] and wait
cd ~/work/megacad/fine; bash start.sh "${1:-Wmega.Exe}"; sleep ${2:-10}; DISPLAY=:541 xdotool mousemove 500 250 click 1; sleep 2
DISPLAY=:541 import -window root PNG8:../shots/start.png; python3 -B -I ctl.py stop
