#!/bin/bash
# tools/box bash stop.sh [all]   ends only our Hatari (by the recorded process group); "all" also ends our Xvfb.
W=${CADP_WORK:-$HOME/tmp/oc-learn-cad-professional-atari}
kill -- -"$(cat "$W/run/hatari.pid")" 2>/dev/null; sleep 2
[ "$1" = all ] && kill "$(cat "$W/run/xvfb.pid")" 2>/dev/null
sleep 1
ps -eo pid,args | grep -E 'hatari .*cad-professional|Xvfb :149' | grep -v grep
