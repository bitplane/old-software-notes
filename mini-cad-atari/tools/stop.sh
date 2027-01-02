#!/bin/bash
# tools/box bash stop.sh [all]   ends only our Hatari (recorded process group); "all" also ends our Xvfb.
W=${W:-~/work/mini-cad-atari}
P=$(cat $W/run/hatari.pid); kill -CONT -- -$P 2>/dev/null; kill -- -$P 2>/dev/null; sleep 1; kill -9 -- -$P 2>/dev/null
[ "$1" = all ] && kill $(cat $W/run/xvfb.pid) 2>/dev/null
sleep 1
ps -eo pid,pgid,args | awk -v p=$P '$2==p'
