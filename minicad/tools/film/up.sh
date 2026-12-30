#!/bin/bash
# from nothing to a clean full-screen drawing window
cd $(dirname $0); export DISPLAY=:350
bash start.sh; bash layout.sh; python3 setup.py
W=$(xdotool search --onlyvisible --name "^MiniCad DEMO" | head -1); xdotool windowsize $W 1024 598; sleep 2; bash pal.sh; sleep 2
import -window root shots/up.png
