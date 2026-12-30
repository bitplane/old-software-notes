#!/bin/bash
# run in the box: stop the newest DOSBox-X that start.sh started
W=~/work/roadeng-early
p=$(awk '$1=="dosbox"{p=$2} END{print p}' $W/out/pids)
[ -n "$p" ] && kill -- -$p 2>/dev/null; sleep 2
