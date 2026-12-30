#!/bin/bash
# tools/box bash stop.sh [all] : ends only our own Hatari (recorded process group); "all" also our Xvfb
cd ${WORK:-~/work/tbxcad-atari} || exit 1
[ -p hatari.fifo ] && timeout 3 bash -c 'echo "hatari-shortcut quit" > hatari.fifo'; sleep 2
p=$(cat hatari.pid); ps -o args= -p "$p" | grep -q oc-film-tbxcad-atari && kill -- -"$p" 2>/dev/null
[ "$1" = all ] && p=$(cat xvfb.pid) && ps -o args= -p "$p" | grep -q "Xvfb :365 " && kill "$p"
true
