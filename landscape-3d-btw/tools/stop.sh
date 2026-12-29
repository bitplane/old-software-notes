#!/bin/bash
# stop.sh [all] : stop only the DOSBox-X we started (all: the hidden display too)
W=${OC_W:-$HOME/tmp/oc-try-landscape-3d-btw}
for f in dosbox $([ "$1" = all ] && echo xvfb); do
  p=$(cat "$W/$f.pid"); kill "$p" 2>/dev/null
  for i in $(seq 30); do kill -0 "$p" 2>/dev/null || break; sleep .2; done
  kill -0 "$p" 2>/dev/null && echo "still running $f $p" || echo "stopped $f $p"
done
