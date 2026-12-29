#!/bin/bash
# run in the box: stop the newest DOSBox-X sandbox that dos.sh started (only that one)
W=${W:-$HOME/work/roadeng-early}
p=$(awk '$1=="dosbox-sandbox"{p=$2} END{print p}' $W/out/pids)
[ -n "$p" ] && kill -- -$p 2>/dev/null; sleep 2
