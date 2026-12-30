#!/bin/bash
# in the box: stop what start.sh and x.sh started, by their ids
W=~/work/allycad
for f in $W/scripts/app.pid $W/scripts/x.pids; do tac $f | while read n p; do kill $p 2>/dev/null && echo stopped $n $p; done; done
