#!/bin/bash
# tools/box bash stop.sh [all]   ends only our Hatari (recorded process group); "all" also ends our Xvfb.
# A recorded id is used only if that process is still ours (ids are reused in the box).
W=${CAMPUS_WORK:-$HOME/work/campus-cad-12es}
ours() { p=$(cat "$1" 2>/dev/null) && [ -n "$p" ] && tr '\0' ' ' </proc/$p/cmdline 2>/dev/null | grep -q -- "$2" && echo $p; }
p=$(ours $W/run/hatari.pid campus-cad) && kill -- -$p 2>/dev/null; sleep 1
[ "$1" = all ] && p=$(ours $W/run/xvfb.pid 'Xvfb :122') && kill $p 2>/dev/null
sleep 1
ps -eo pid,args | grep -E 'hatari .*campus-cad|Xvfb :122' | grep -v grep
