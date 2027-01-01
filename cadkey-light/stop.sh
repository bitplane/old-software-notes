#!/bin/bash
# stops what boot.sh started, by the saved ids
W=~/work/cadkey-light
P=$(cat $W/s/sandbox.pid); kids() { for c in $(cat /proc/$1/task/$1/children 2>/dev/null); do kids $c; echo $c; done; }
L="$(kids $P) $P"; kill -CONT $L 2>/dev/null; kill $L 2>/dev/null; sleep 1; kill -9 $L 2>/dev/null
X=$(cat $W/s/xvfb.pid); grep -q Xvfb /proc/$X/cmdline 2>/dev/null && kill $X; for i in $(seq 40); do grep -q Xvfb /proc/$X/cmdline 2>/dev/null || break; sleep .25; done; sleep .5; echo stopped
