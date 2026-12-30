#!/bin/bash
# tools/box bash stop.sh [all]   ends only our Hatari (recorded process group); "all" also our Xvfb
W=${FC_WORK:-~/work/first-cadd-atari}
kill -- -$(cat $W/run/hatari.pid) 2>/dev/null; sleep 2
[ "$1" = all ] && kill -- -$(cat $W/run/xvfb.pid) 2>/dev/null
sleep 1
ps -eo pid,args | grep -E 'hatari .*oc-film-first-cadd|Xvfb :306' | grep -v grep
