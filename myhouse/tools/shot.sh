#!/bin/bash
# tools/box bash shot.sh NAME  - screenshot of :114 into shots/NAME.png, and list window titles
W=$HOME/work/myhouse; mkdir -p $W/shots
DISPLAY=:114 import -window root $W/shots/$1.png
DISPLAY=:114 xdotool search --onlyvisible --name . getwindowname %@ 2>/dev/null | head -20
