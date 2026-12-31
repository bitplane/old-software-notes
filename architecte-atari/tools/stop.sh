#!/bin/bash
# tools/box bash stop.sh [all]   ends only our Hatari (recorded process group); "all" also ends our Xvfb.
W=${ARC_WORK:-$HOME/work/architecte-atari}
[ -f $W/run/hatari.pid ] && { kill -CONT -- -$(cat $W/run/hatari.pid) 2>/dev/null; kill -- -$(cat $W/run/hatari.pid) 2>/dev/null; }; sleep 1
[ "$1" = all ] && kill $(cat $W/run/xvfb.pid) 2>/dev/null
sleep 1
