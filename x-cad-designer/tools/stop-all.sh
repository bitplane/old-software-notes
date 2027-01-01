#!/bin/bash
# stop-all.sh : continue, then stop the sandbox's whole process tree and Xvfb (own pids only)
W=$(cd "$(dirname "$0")" && pwd)
tree(){ echo "$1"; for c in $(ps -o pid= --ppid "$1"); do tree "$c"; done; }
P=$(tree "$(cat "$W/fsuae.pid")")
kill -CONT $P 2>/dev/null; kill $P 2>/dev/null; sleep 2; kill "$(cat "$W/xvfb.pid")" 2>/dev/null; sleep 1
ps -o pid,args -p "$(echo $P "$(cat "$W/xvfb.pid")" | tr ' ' ,)"
