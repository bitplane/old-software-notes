#!/bin/bash
# restart.sh PICTURE - on the PC's machine: start bCAD afresh, catch the mouse, one new full-screen drawing
cd ~/tmp/bcad-learn; export DISPLAY=:611; tools/pc wake; tools/pc stop; sleep 2; date; tools/pc start 300 "cd \\bcad;bcad"; sleep 8; xdotool mousemove 900 700 click 1; sleep 1; tools/pc shot $1; python3 tools/bc.py N; tools/pc nap
