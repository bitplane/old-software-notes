#!/bin/bash
# tools/box timeout 60 bash stop.sh [all]   quit xplus4 (flushes the disk); "all" also stops the display
W=$HOME/work/cad-system-plus4; cd $W || exit 1
E=$(cat emu.pid)
if [ "$(cat /proc/$E/comm 2>/dev/null)" = xplus4 ]; then
  kill -CONT $E
  timeout 5 bash -c 'echo "detach 8" > kb.fifo'; sleep 1; timeout 5 bash -c 'echo quit > kb.fifo'; sleep 3
  [ "$(cat /proc/$E/comm 2>/dev/null)" = xplus4 ] && { kill $E; sleep 2; }
fi
if [ "$1" = all ]; then kill $(cat openbox.pid) 2>/dev/null; sleep .5; kill $(cat xvfb.pid) 2>/dev/null; fi
echo stopped
