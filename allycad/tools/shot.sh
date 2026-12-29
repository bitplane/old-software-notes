#!/bin/bash
# run in the box: shot.sh NAME [WAIT] - screenshot of :111 to shots/NAME.png
sleep ${2:-1}; DISPLAY=:111 import -window root ${ALLY_WORK:-$HOME/work/allycad}/shots/$1.png
