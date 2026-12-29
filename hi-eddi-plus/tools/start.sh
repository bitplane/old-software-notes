#!/bin/bash
# tools/box bash ~/work/hi-eddi-plus/scripts/start.sh [DISPLAY]
# EXTRA="..." adds VICE options; to catch printing: -iecdevice4 -device4 1 -pr4drv raw -pr4output text -pr4txtdev 0 -prtxtdev1 FILE
# Boots Hi-Eddi Plus in VICE x64sc in the sandbox (no network). Needs in $W: roms/ (4 C64/1541 ROMs),
# disks/a.d64 (copy of HIEDDI_A.D64), disks/data.d64 (blank: c1541 -format "data,01" d64 data.d64).
D=${1:-135}; W=$HOME/work/hi-eddi-plus; T=~/oldcad-data/tools
cd "$W" || exit 1; export LANG=C.UTF-8; mkdir -p shots
[ -S /tmp/.X11-unix/X$D ] || { setsid Xvfb :$D -screen 0 1024x768x24 -nolisten tcp >xvfb.log 2>&1 </dev/null & echo $! >xvfb.pid; sleep 1
  DISPLAY=:$D setsid openbox >openbox.log 2>&1 </dev/null & echo $! >openbox.pid; sleep 1; }
printf '%s\n' '[Version]' ConfigVersion=3.9 '' '[C64SC]' KeySetEnable=1 KeySet1North=65455 KeySet1South=65450 \
  KeySet1West=65453 KeySet1East=65451 KeySet1Fire=65421 >vicerc
setsid $T/sandbox --display $D "$W" -- x64sc -config $W/vicerc +confirmonexit \
  -kernal $W/roms/kernal-901227-03.bin -basic $W/roms/basic-901226-01.bin -chargen $W/roms/chargen-901225-01.bin \
  -dos1541 "$W/roms/dos1541-325302-01+901229-05.bin" -drive8type 1541 -drive8truedrive +sound \
  -joydev2 2 -keyset $EXTRA -autostart "$W/disks/${DISK:-a.d64}:hi-eddi+" >vice.log 2>&1 </dev/null &
echo $! >vice.pid   # normal way out: Alt+Q in the window, so that written files are closed
