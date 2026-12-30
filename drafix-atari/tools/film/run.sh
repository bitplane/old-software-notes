#!/usr/bin/env bash
# run.sh STATE|boot SCENE...   (inside the box) fresh emulator, then the scenes
W=~/work/drafix-atari
$W/tools/stop.sh; s=$1; shift
if [ $s = boot ]; then $W/tools/session.sh; sleep 24; else $W/tools/session.sh $W/takes/$s.sav; sleep 5; fi
for i in $(seq 60); do timeout 20 python3 -c "import sys; sys.path.insert(0,\"$W/tools\"); import dfx; print(dfx.vbl())" 2>/dev/null && break; sleep 1; done; timeout 560 python3 $W/tools/scenes.py "$@"
