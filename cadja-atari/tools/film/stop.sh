#!/bin/bash
# tools/box bash stop.sh [all] : ends only our own Hatari (recorded process group); "all" also our Xvfb
cd ${WORK:-~/work/cadja-atari} || exit 1
[ -p hatari.fifo ] && timeout 3 bash -c 'echo "hatari-shortcut quit" > hatari.fifo'; sleep 2
p=$(cat hatari.pid 2>/dev/null); [ -n "$p" ] && ps -o args= -p "$p" | grep -q oc-film-cadja-atari && kill -- -"$p" 2>/dev/null
[ "$1" = all ] && p=$(cat xvfb.pid) && ps -o args= -p "$p" | grep -q "Xvfb :376 " && kill "$p"
true
