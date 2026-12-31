#!/bin/bash
# tools/box timeout 60 bash start.sh      start Xvfb :265 and xplus4, then pause it
W=~/work/cad-system-plus4; D=265; cd $W || exit 1
[ -S /tmp/.X11-unix/X$D ] || { setsid Xvfb :$D -screen 0 1024x768x24 -nolisten tcp >xvfb.log 2>&1 </dev/null & echo $! >xvfb.pid; sleep 1
  DISPLAY=:$D setsid openbox >openbox.log 2>&1 </dev/null & echo $! >openbox.pid; sleep 1; }
printf '[Version]\nConfigVersion=3.9\n' >vicerc
[ -f disk/data.d64 ] || c1541 -format "data,01" d64 disk/data.d64 >/dev/null
rm -f $W/kb.fifo
LANG=C.UTF-8 setsid "${WORKSHOP:?folder that holds tools/sandbox}"/tools/sandbox --display $D "$W" -- bash $W/scripts/inner.sh $W >vice.log 2>&1 </dev/null &
echo $! >vice.pid
sleep 8
tree() { echo $1; for c in $(ps -o pid= --ppid $1); do tree $c; done; }
for p in $(tree $(cat vice.pid)); do [ "$(cat /proc/$p/comm 2>/dev/null)" = xplus4 ] && echo $p >emu.pid; done
kill -STOP $(cat emu.pid); echo emu $(cat emu.pid)
