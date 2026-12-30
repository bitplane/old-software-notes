#!/bin/bash
# tools/box bash WORK/scripts/run.sh script.py [args]   (WORK is the work folder; these tools sit in WORK/scripts)
D=${D:-353}; W=$(cd "$(dirname "$0")/.." && pwd); T=~/oldcad-data/tools; cd $W; export LANG=C.UTF-8
[ -S /tmp/.X11-unix/X$D ] || { setsid Xvfb :$D -screen 0 1024x768x24 -nolisten tcp >xvfb.log 2>&1 </dev/null & echo $! >xvfb.pid; sleep 1; }
printf '%s\n' '[Version]' ConfigVersion=3.9 '' '[C64SC]' >vicerc
# the sandbox clears the environment, so these go in by file
printf 'export DISK=%s FAST=%s VOPT=%q\n' "${DISK:-a.d64}" "${FAST:-0}" "${VOPT:-}" >env.sh
exec timeout ${TO:-500} $T/sandbox --display $D "$W" -- bash $W/scripts/inner.sh $W $W/scripts/"$@"
