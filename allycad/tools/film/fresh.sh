#!/bin/bash
# in the box: stop our own AllyCAD (by its id), start it again, log in, maximize, close the empty side pane
W=~/work/allycad; export DISPLAY=:340
if [ -f $W/scripts/app.pid ]; then read _ p <$W/scripts/app.pid; kill $p 2>/dev/null; for i in $(seq 20); do kill -0 $p 2>/dev/null || break; sleep .5; done; sleep 2; fi
bash $W/scripts/start.sh
for i in $(seq 90); do xdotool search --name "Enter.*Name" >/dev/null 2>&1 && break; sleep 1; done; sleep 2
timeout 100 python3 $W/scripts/do.py - "k Return" "s 5" "c 998 9" "s 2" "c 68 147" "s 1"
