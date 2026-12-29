#!/bin/bash
# tools/box bash stop.sh - end this job's programs on :114, by process id, then openbox and Xvfb.
# wineserver -k from outside does NOT work: each sandbox has its own /tmp, so kill the sandbox script and all inside it ends.
W=$HOME/work/myhouse
list(){ ps -eo pid=,args= | awk '$2 ~ /bash$/ && /tools\/sandbox --display 114 .*oc-try-myhouse/ {print $1}'; }
for p in $(list); do kill "$p"; done
sleep 4
for f in openbox xvfb; do [ -f $W/$f.pid ] && kill "$(cat $W/$f.pid)" 2>/dev/null; done
sleep 3
ps -eo pid=,args= | grep -E 'oc-try-myhouse|Xvfb :114|myhouse\.exe' | grep -vE 'grep|stop\.sh' | cut -c1-120 || echo "nothing left"
