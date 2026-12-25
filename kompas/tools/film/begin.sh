#!/bin/bash
# begin.sh - restart KOMPAS and get past its two start boxes, so that nothing is remembered from before. Tries three times; fails if the program isn't there.
cd ~/tmp/kompas-learn; export DISPLAY=:601 PATH=$PWD/tools:$PATH
blue() { import -window root -crop 1x1+$1+$2 +repage -depth 8 txt:- | grep -q "#3[0-9A-F]9[0-9A-F]F"; }   # an active title bar at this place
for try in 1 2 3; do
    stop; sleep 3; go 2>/dev/null; ok=
    for i in $(seq 40); do blue 400 86 && { ok=1; break; }; sleep 1; done
    [ "$ok" ] || { echo "try $try: no start box"; continue; }
    sleep 2; m 405,403 w:4 514,440 w:2 568,42 w:2; blue 700 34 && { echo up; exit 0; }
    echo "try $try: no main window"
done
echo DEAD; exit 1
