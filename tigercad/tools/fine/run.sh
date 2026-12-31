#!/bin/bash
# run.sh NAME : (re)start tools/NAME.py in the background, log in NAME.log
cd ~/work/tigercad; [ -f py.pid ] && kill $(cat py.pid) 2>/dev/null; sleep .3
DISPLAY=:1730 xdotool key Escape Escape Escape
for n in "$@"; do echo "exec(open('$W/tools/$n.py').read())"; done >/dev/null
setsid python3 tools/chain.py "$@" >$1.log 2>&1 </dev/null & echo $! >py.pid
