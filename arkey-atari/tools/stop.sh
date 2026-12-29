#!/bin/bash
# tools/box bash stop.sh [all]   ends only our Hatari (recorded process group); "all" also ends our Xvfb.
W=${W:-$HOME/work/arkey-atari}; R=$W/run2; N=${ARKDISP:-165}
kill -- -$(cat $R/hatari.pid) 2>/dev/null; sleep 2
[ "$1" = all ] && kill $(cat $R/xvfb.pid) 2>/dev/null
sleep 1
ps -eo pid,args | grep -E "hatari .*arkey|Xvfb :$N" | grep -v grep
true
