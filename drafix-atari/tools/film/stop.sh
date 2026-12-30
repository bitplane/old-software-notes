#!/usr/bin/env bash
# Stop only our own Hatari and Xvfb (inside the box).
W=~/work/drafix-atari
h=$(pgrep -f "bin/hatari --configfile $W/hatari.cfg" | while read p; do [ "$(cat /proc/$p/comm)" = hatari ] && echo $p; done)
[ -n "$h" ] && kill $h; sleep 1; x=$(cat $W/xvfb.pid); [ "$(cat /proc/$x/comm 2>/dev/null)" = Xvfb ] && kill $x; sleep .5
