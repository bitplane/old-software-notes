#!/bin/bash
# tools/box bash stop.sh [all]   ends only our Hatari (recorded process group); "all" also ends our Xvfb.
W=$HOME/work/tbxcad-atari; N=${TBX_DISPLAY:-177}
p=$(cat $W/run/hatari.pid); ps -o args= -p "$p" | grep -q oc-try-tbxcad-atari && kill -- -"$p"
sleep 1
if [ "$1" = all ]; then p=$(cat $W/run/xvfb-$N.pid); ps -o args= -p "$p" | grep -q "Xvfb :$N " && kill "$p"; fi
sleep 1
ps -eo pid,args | grep -E "hatari .*oc-try-tbxcad-atari|Xvfb :$N " | grep -v grep
