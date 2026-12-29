#!/bin/bash
# tools/box timeout 60 bash stop.sh : end what up.sh and run.sh started, by process id
W=${WORK:-$HOME/tmp/oc-learn-archicad-6-demo}; DPY=${DPY:-178}
for p in $(awk '{print $3}' $W/scripts/sandbox.pids 2>/dev/null) $(cat $W/scripts/openbox.pid $W/scripts/xvfb.pid); do
  [ -d /proc/$p ] || continue
  case $(tr '\0' ' ' </proc/$p/cmdline) in *learn-archicad-6-demo*|*openbox*|*"Xvfb :$DPY"*) kill $p && echo "stopped $p";; esac
done
