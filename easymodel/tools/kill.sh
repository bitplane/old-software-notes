#!/bin/bash
# stop only our Wine (the sandbox started by start.sh) by process id; use when a window is stuck
W=${W:-$HOME/work/easymodel}; [ -f $W/wine.pid ] || exit 0
tree() { local c; for c in $(ps -o pid= --ppid $1); do tree $c; done; echo $1; }
p=$(tree "$(cat $W/wine.pid)"); kill $p 2>/dev/null; sleep 2; kill -9 $p 2>/dev/null; rm -f $W/wine.pid; true
