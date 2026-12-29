# stop my own MAME (saves changed disks) and nothing else
W=${W:-$HOME/work/dyoh-int}
if [ -f $W/cfg/mame.pid ]; then
  p=$(cat $W/cfg/mame.pid)
  if tr '\0' ' ' </proc/$p/cmdline 2>/dev/null | grep -q oc-try-dyoh-int; then
    q=$p; while [ -n "$q" ]; do x=${q%% *}; q=${q#$x}; q=${q# }; kill -CONT $x 2>/dev/null; c=$(cat /proc/$x/task/$x/children 2>/dev/null); q="$c $q"; q=${q# }; q=${q% }; done
    echo exit > $W/cfg/cmd.txt; sleep 4; kill $p 2>/dev/null; fi
  rm -f $W/cfg/mame.pid
fi
