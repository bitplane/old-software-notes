#!/bin/bash
# Inside the box: stop only what start.sh started, by process id. "all" also stops openbox and Xvfb.
W=${WORK:?set WORK to the work folder}
tree() { local c; for c in $(ps -o pid= --ppid $1); do tree $c; done; echo $1; }
P=$(cat $W/emu/b2.pid 2>/dev/null)
if [ -n "$P" ] && grep -qa -- "$W" /proc/$P/cmdline 2>/dev/null; then
  list=$( { tree $P; ps -eo pid,sess | awk -v s=$P '$2==s{print $1}'; } | sort -u)
  for p in $list; do kill $p 2>/dev/null; done; sleep 2
  for p in $list; do kill -9 $p 2>/dev/null; done
fi
if [ "$1" = all ]; then
  P=$(cat $W/emu/openbox.pid 2>/dev/null); [ -n "$P" ] && grep -qa openbox /proc/$P/cmdline 2>/dev/null && kill $P
  P=$(cat $W/emu/xvfb.pid 2>/dev/null); [ -n "$P" ] && grep -qa 'Xvfb.:381' /proc/$P/cmdline 2>/dev/null && kill $P
fi
exit 0
