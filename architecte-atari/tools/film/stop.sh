#!/bin/bash
# tools/box bash stop.sh [all] : ends only our own Hatari (recorded process group); "all" also our Xvfb
cd ${WORK:-~/work/architecte-atari} || exit 1
p=$(cat hatari.pid 2>/dev/null)
if [ -n "$p" ] && ps -o args= -p "$p" | grep -q oc-film-architecte-atari; then
  kill -CONT -- -"$p" 2>/dev/null
  [ -p hatari.fifo ] && timeout 3 bash -c 'echo "hatari-shortcut quit" > hatari.fifo'; sleep 2
  kill -- -"$p" 2>/dev/null
fi
[ "$1" = all ] && p=$(cat xvfb.pid) && ps -o args= -p "$p" | grep -q "Xvfb :400 " && kill "$p"
true
