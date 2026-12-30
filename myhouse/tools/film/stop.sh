#!/bin/bash
# in the box: end this job's programs on :368, by process id
W=$(dirname "$(dirname "$(readlink -f "$0")")")
for f in sandbox openbox xvfb; do [ -f $W/$f.pid ] && kill "$(cat $W/$f.pid)" 2>/dev/null; sleep 3; done
ps -eo pid=,args= | grep -E 'oc-film-myhouse|Xvfb :368' | grep -vE 'grep|stop\.sh' | cut -c1-150 || echo "nothing left"
