#!/bin/bash
# start our Hatari (killing the one we started before, if any) and get to an empty A4 drawing in area 1
W=~/work/cad-professional-atari-data; G=$(cat $W/run/hatari.pid 2>/dev/null)
if [ -n "$G" ] && grep -qa hatari /proc/$G/cmdline 2>/dev/null; then kill -CONT -- -$G; kill -- -$G; sleep 3; fi
SHOP=${SHOP:?set SHOP to the workshop} CADP_WORK=$W bash $W/d2/start.sh
echo "pid $(cat $W/run/hatari.pid)"; sleep 12; bash $W/d2/run.sh ${1:-boot.py}
