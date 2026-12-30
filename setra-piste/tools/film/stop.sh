#!/bin/bash
# end the program started by start.sh ("all": the display too), by pid
J=~/work/setra-piste; [ -d $J ] || J=~/work/setra-piste
tree(){ for c in $(ps -o pid= --ppid $1); do tree $c; done; echo $1; }
[ -f $J/app.pid ] && kill $(tree $(cat $J/app.pid)) 2>/dev/null; sleep 3
[ "$1" = all ] && kill $(cat $J/openbox.pid) $(cat $J/xvfb.pid); true
