#!/bin/bash
# fresh copy of the never-started prefix, start, run take.py
W=$(cd "$(dirname "$0")/.." && pwd)
[ -f $W/sandbox.pid ] && bash $W/tools/stop.sh
mv $W/wp $W/wp_$(date +%H%M%S)
cp -a --reflink=auto $W/wp0 $W/wp
bash $W/tools/start.sh
timeout 1500 python3 $W/tools/take.py "$@"
