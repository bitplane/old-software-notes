#!/bin/bash
# tools/box bash stop.sh [all]   ends only our Hatari (recorded process group); "all" also ends our Xvfb.
W=${CADJA_WORK:-$HOME/tmp/oc-learn-cadja-atari}
kill -- -$(cat $W/run/hatari.pid) 2>/dev/null; sleep 1
[ "$1" = all ] && kill $(cat $W/run/xvfb.pid) 2>/dev/null
sleep 1
ps -eo pid,args | grep -E "hatari .*oc-learn-cadja|Xvfb :${CADJA_DISPLAY:-163}" | grep -v grep
