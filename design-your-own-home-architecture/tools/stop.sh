W=${W:-$HOME/work/apple2}
if [ -f $W/cfg/mame.pid ]; then
  p=$(cat $W/cfg/mame.pid)
  if tr '\0' ' ' </proc/$p/cmdline 2>/dev/null | grep -q oc-try-apple2; then
    echo exit > $W/cfg/cmd.txt; sleep 3; kill $p 2>/dev/null; fi
  rm -f $W/cfg/mame.pid
fi
