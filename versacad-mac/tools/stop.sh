#!/bin/bash
# stop.sh : stop only our Basilisk II (by the pid saved by start.sh and its children)
J=$HOME/work/versacad-mac
tree() { local c; for c in $(ps -o pid= --ppid $1); do tree $c; done; echo $1; }
P=$(cat $J/emu/b2.pid)
ours=$(ps -eo pid,sess,comm | awk -v s=$P '$2==s{print $1}')
for p in $(tree $P) $ours; do kill $p 2>/dev/null; done; sleep 2
for p in $ours; do kill -9 $p 2>/dev/null; done; true
