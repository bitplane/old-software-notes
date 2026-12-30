#!/bin/bash
W=~/work/archicad-5-demo
for f in sandbox openbox xvfb; do
  p=$(cat $W/scripts/$f.pid 2>/dev/null); [ -n "$p" ] && [ -d /proc/$p ] || continue
  case $(tr '\0' ' ' </proc/$p/cmdline) in *film-archicad-5-demo*|*openbox*|*"Xvfb :367"*) kill $p && echo "stopped $f $p";; esac
done
