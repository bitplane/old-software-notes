#!/bin/bash
# run in the box: stop only what these scripts started (ids in out/pids), after checking each is still ours
W=${W:-$HOME/work/roadeng-early}
while read -r what p; do
  c=$(tr '\0' ' ' </proc/$p/cmdline 2>/dev/null) || continue
  case $c in *oc-try-roadeng-early*|*"Xvfb :131"*|openbox*) echo "stop $what $p"; kill -- -$p 2>/dev/null || kill $p;; esac
done < <(tac $W/out/pids)
sleep 3
ps -eo pid,args | grep -E 'oc-try-roadeng-early|Xvfb :131' | grep -v -E 'grep|end.sh'
