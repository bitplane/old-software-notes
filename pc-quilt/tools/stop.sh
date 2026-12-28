#!/bin/sh
# stop.sh [all] - stop the DOSBox-X we started (by pid); with "all", our Xvfb too.
# Close the program inside Windows first if its settings or files matter.
HERE=$(cd "$(dirname "$0")" && pwd)
. "$HERE/env.sh"
for f in dosbox ${1:+xvfb}; do
  [ -f "$W/$f.pid" ] || continue
  p=$(cat "$W/$f.pid")
  kill "$p" 2>/dev/null
  i=0; while kill -0 "$p" 2>/dev/null && [ $i -lt 30 ]; do sleep .2; i=$((i+1)); done
  kill -0 "$p" 2>/dev/null && echo "still running: $f $p" || rm -f "$W/$f.pid"
done
