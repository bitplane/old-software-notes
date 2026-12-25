#!/bin/bash
# app.sh [PROGRAM] - starts MegaCAD (or another of its programs, as a path below C:\MEGA) in a Wine desktop on the hidden display
cd ~/tmp/megacad-learn; p=${1:-Wmega.Exe}; d=$(dirname "$p"); echo "cd /box/pfx2/drive_c/MEGA/$d && /opt/wine-stable/bin/wine explorer /desktop=mega,1024x768 $(basename "$p")" > box/cmd
