#!/bin/bash
# tools/box bash start.sh [WORKDIR] [DISPLAY]     starts "cad boot" from WORKDIR/disk.d64 in VICE x64sc.
# First put into WORKDIR (a work folder, $HOME/tmp/... in the box): disk.d64 (a COPY of original/*.d64) and roms/
# (kernal-901227-03.bin, basic-901226-01.bin, chargen-901225-01.bin, dos1541-325302-01+901229-05.bin).
# Quit with drive.sh quit (Alt+Q), never with kill: a killed VICE leaves saved files unclosed.
W=${1:-${W:-~/work/cad-m-c64}} D=${2:-${D:-147}}; SHOP=${SHOP:?set SHOP to the folder that holds tools/sandbox}; cd "$W" || exit 1
[ -S /tmp/.X11-unix/X$D ] || { setsid Xvfb :$D -screen 0 1024x768x24 -nolisten tcp >xvfb.log 2>&1 </dev/null & echo $! >xvfb.pid; sleep 1
  DISPLAY=:$D setsid openbox >openbox.log 2>&1 </dev/null & echo $! >openbox.pid; sleep 1; }
printf '%s\n' '[Version]' ConfigVersion=3.9 '' '[C64SC]' KeySetEnable=1 KeySet1North=65455 KeySet1South=65450 \
  KeySet1West=65453 KeySet1East=65451 KeySet1Fire=65421 >vicerc
LANG=C.UTF-8 setsid "$SHOP/tools/sandbox" --display $D "$W" -- x64sc -config $W/vicerc \
  -kernal $W/roms/kernal-901227-03.bin -basic $W/roms/basic-901226-01.bin -chargen $W/roms/chargen-901225-01.bin \
  -dos1541 "$W/roms/dos1541-325302-01+901229-05.bin" -drive8type 1541 -drive8truedrive +sound +confirmonexit \
  -joydev2 2 -keyset -autostart "$W/disk.d64:cad boot" >vice.log 2>&1 </dev/null &
echo $! >vice.pid
# At the title press 1 (drive.sh k:1); loading takes about 25 s in warp mode (Alt+W).
