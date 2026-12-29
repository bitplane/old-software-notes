#!/bin/bash
# Run inside the box: start.sh [DOS command ...]. Xvfb on :293, DOSBox-X in the sandbox, at most 40 min.
set -eu
W=~/work/power-cadd
if ! DISPLAY=:293 xdpyinfo >/dev/null 2>&1; then
  setsid nohup Xvfb :293 -screen 0 1280x1024x24 -nolisten tcp -extension GLX </dev/null >$W/run/xvfb.log 2>&1 &
  echo $! >$W/run/xvfb.pid
  for i in $(seq 50); do DISPLAY=:293 xdpyinfo >/dev/null 2>&1 && break; sleep .2; done
fi
args=(-c 'mount c c' -c 'c:'); for c in "$@"; do args+=(-c "$c"); done
cd $W
setsid nohup timeout 2700 ~/oldcad-data/tools/sandbox --display 293 $W -- dosbox-x -conf tools/dosbox.conf -fastlaunch -nomenu "${args[@]}" </dev/null >$W/run/dosbox.log 2>&1 &
echo $! >$W/run/dosbox.pid
