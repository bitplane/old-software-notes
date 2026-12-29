#!/bin/bash
# stop.sh DISPLAYNUM : stop only the processes start.sh recorded for that display
W=${VCW:-$HOME/tmp/oc-try-versacad}; N=${1:?usage: stop.sh DISPLAYNUM}
for k in dosbox xvfb; do
  f=$W/run/$k-$N.pid; [ -f "$f" ] || continue
  p=$(cat "$f")
  case "$(cat /proc/$p/comm 2>/dev/null)" in dosbox-x|Xvfb) kill $p; sleep 1; [ -d /proc/$p ] && kill -9 $p 2>/dev/null;; esac
  rm -f "$f"
done
