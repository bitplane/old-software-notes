#!/bin/bash
# tree.sh STOP|CONT|KILL|TERM - signal my sandbox and all that it started
W=~/work/isoptikon; r=$(cat $W/sand.pid 2>/dev/null) || exit 0
[ -e /proc/$r ] || exit 0; grep -qa sandbox /proc/$r/cmdline || exit 0
all="$r"; q="$r"
while [ "$q" ]; do n=""; for p in $q; do for c in $(cat /proc/$p/task/*/children 2>/dev/null); do n="$n $c"; done; done; all="$all $n"; q=$(echo $n); done
kill -$1 $all 2>/dev/null; true
