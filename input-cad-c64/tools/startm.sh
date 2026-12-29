#!/bin/bash
# tools/box bash ~/work/input-cad-c64/scripts/start.sh DISK.g64   (DISK in the work folder; display 160)
D=160 W=$HOME/work/input-cad-c64; cd "$W" || exit 1
[ -S /tmp/.X11-unix/X$D ] || { setsid Xvfb :$D -screen 0 1024x768x24 -nolisten tcp >xvfb.log 2>&1 & echo $! >xvfb.pid; sleep 1
  DISPLAY=:$D setsid openbox >openbox.log 2>&1 & echo $! >openbox.pid; sleep 1; }
printf '%s\n' '[Version]' ConfigVersion=3.9 '' '[C64SC]' KeySetEnable=1 KeySet1North=65455 KeySet1South=65450 \
  KeySet1West=65453 KeySet1East=65451 KeySet1Fire=65421 >vicerc
LANG=C.UTF-8 setsid ~/oldcad-data/tools/sandbox --display $D "$W" -- bash $W/scripts/inner.sh -config $W/vicerc +confirmonexit -remotemonitor -remotemonitoraddress ip4://127.0.0.1:6510 -directory "$W/vd/vice-3.9/data:\$\$" -iecdevice4 -device4 1 -pr4drv mps803 -pr4output graphics -pr4txtdev 0 $EXTRA \
  -kernal $W/roms/kernal-901227-03.bin -basic $W/roms/basic-901226-01.bin -chargen $W/roms/chargen-901225-01.bin \
  -dos1541 "$W/roms/dos1541-325302-01+901229-05.bin" -drive8type 1541 -drive8truedrive +sound \
  -joydev2 2 -keyset -autostart "$W/$1" >vice.log 2>&1 </dev/null &
echo $! >vice.pid
