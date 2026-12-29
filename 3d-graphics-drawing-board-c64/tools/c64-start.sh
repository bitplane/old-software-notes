#!/bin/bash
# tools/box bash ~/work/3d-graphics-drawing-board-c64/scripts/c64-start.sh JOB DISPLAY /home/user/tmp/oc-JOB/disk.d64 ["prg name"]
# needs JOB's work folder to hold roms/ (the four VICE system ROMs) and a copy of the disk
J=$1 D=$2 W=$HOME/tmp/oc-$1; cd "$W" || exit 1
[ -S /tmp/.X11-unix/X$D ] || { setsid Xvfb :$D -screen 0 1024x768x24 -nolisten tcp >xvfb.log 2>&1 & echo $! >xvfb.pid; sleep 1
  DISPLAY=:$D setsid openbox >openbox.log 2>&1 & echo $! >openbox.pid; sleep 1; }
printf '%s\n' '[Version]' ConfigVersion=3.9 '' '[C64SC]' KeySetEnable=1 KeySet1North=65455 KeySet1South=65450 \
  KeySet1West=65453 KeySet1East=65451 KeySet1Fire=65421 >vicerc
LANG=C.UTF-8 setsid ~/oldcad-data/tools/sandbox --display $D "$W" -- x64sc -config $W/vicerc +confirmonexit \
  -kernal $W/roms/kernal-901227-03.bin -basic $W/roms/basic-901226-01.bin -chargen $W/roms/chargen-901225-01.bin \
  -dos1541 "$W/roms/dos1541-325302-01+901229-05.bin" -drive8type 1541 -drive8truedrive +sound \
  -joydev2 2 -keyset -autostart "$3${4:+:$4}" >vice.log 2>&1 </dev/null &
echo $! >vice.pid   # leave with Alt+Q in the window (keeps saved files closed)
sleep 2
