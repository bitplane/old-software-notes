W=$HOME/work/hires-arch
if [ -f $W/cfg/mame.pid ]; then
  p=$(cat $W/cfg/mame.pid)
  if tr '\0' ' ' </proc/$p/cmdline 2>/dev/null | grep -q oc-try-hires-arch; then
    echo exit > $W/cfg/cmd.txt; sleep 3; kill $p 2>/dev/null; fi
  rm -f $W/cfg/mame.pid
fi
