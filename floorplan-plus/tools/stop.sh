#!/bin/bash
# stop only what start.sh started, by process id. Quit the program (File > Exit) first if it has work to keep.
B=${B:-$HOME/tmp/oc-try-floorplan-plus}
for f in dosbox xvfb; do
  [ -f "$B/$f.pid" ] || continue
  p=$(cat "$B/$f.pid"); kill "$p" 2>/dev/null; sleep 1; kill -0 "$p" 2>/dev/null && kill -9 "$p"; rm -f "$B/$f.pid"
done
