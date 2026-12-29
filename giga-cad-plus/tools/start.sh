#!/bin/bash
# start.sh [DISPLAY] - run inside tools/box. Boots GIGA-CAD Plus in VICE x64sc in the sandbox (no network).
# Needs in $W: roms/ (4 ROMs), disks/system.d64 (copy of GIGCAD1.D64), disks/data.d64.
D=${1:-132}; W=$HOME/work/giga-cad-plus; T=${SHOP:?set SHOP to the workshop folder}/tools
cd "$W"; export LANG=C.UTF-8
[ -S /tmp/.X11-unix/X$D ] || { setsid Xvfb :$D -screen 0 1024x768x24 -nolisten tcp >xvfb.log 2>&1 & echo $! >xvfb.pid; sleep 1
  DISPLAY=:$D setsid openbox >openbox.log 2>&1 & echo $! >openbox.pid; sleep 1; }
[ -f disks/data.d64 ] || c1541 -format "data,01" d64 disks/data.d64 >/dev/null 2>&1
setsid $T/sandbox --display $D "$W" -- x64sc -config $W/scripts/vicerc +confirmonexit \
  -kernal $W/roms/kernal-901227-03.bin -basic $W/roms/basic-901226-01.bin -chargen $W/roms/chargen-901225-01.bin \
  -dos1541 "$W/roms/dos1541-325302-01+901229-05.bin" -drive8type 1541 -drive8truedrive +sound \
  -joydev2 2 -keyset -autostart "$W/disks/work.d64:giga-cad plus" >vice.log 2>&1 </dev/null &
echo $! >vice.pid
