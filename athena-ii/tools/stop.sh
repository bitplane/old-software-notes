#!/bin/bash
# tools/box bash stop.sh [all]   ends only our Hatari (recorded process group); "all" also ends our Xvfb.
W=${ATHENA_WORK:-$HOME/tmp/oc-learn-athena-ii}
kill -- -$(cat $W/run/hatari.pid) 2>/dev/null; sleep 1
[ "$1" = all ] && kill $(cat $W/run/xvfb.pid) 2>/dev/null
sleep 1
ps -p "$(cat $W/run/hatari.pid),$(cat $W/run/xvfb.pid)" -o pid,args
