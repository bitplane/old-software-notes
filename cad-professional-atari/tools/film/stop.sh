#!/bin/bash
# tools/box bash stop.sh [all]   ends only our Hatari (by the recorded process group); "all" also ends our Xvfb.
W=${CADP_WORK:-~/work/cad-professional-atari}
kill -- -"$(cat "$W/run/hatari.pid")" 2>/dev/null; sleep 2
[ "$1" = all ] && kill "$(cat "$W/run/xvfb.pid")" 2>/dev/null
sleep 1

