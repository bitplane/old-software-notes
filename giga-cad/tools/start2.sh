#!/bin/bash
# start.sh [DISK.d64] - run inside tools/box. Boots Giga-CAD 1.0 ("loader") in VICE x64sc, sandboxed (no network).
# W (work folder) needs roms/ (4 C64 and 1541 ROMs), scripts/ (these files) and disks/work.d64. D = display number.
D=${D:-158}; W=${W:-$HOME/work/giga-cad}; T=${T:-~/oldcad-data/tools}; DISK=${1:-$W/disks/work.d64}
cd "$W" || exit 1; export LANG=C.UTF-8
[ -S /tmp/.X11-unix/X$D ] || { setsid Xvfb :$D -screen 0 1024x768x24 -nolisten tcp >xvfb.log 2>&1 & echo $! >xvfb.pid; sleep 1
  DISPLAY=:$D setsid openbox >openbox.log 2>&1 & echo $! >openbox.pid; sleep 1; }
printf '%s\n' '[Version]' ConfigVersion=3.9 '' '[C64SC]' KeySetEnable=1 KeySet1North=65455 KeySet1South=65450 \
  KeySet1West=65453 KeySet1East=65451 KeySet1Fire=65421 >vicerc
rm -f mon.out
setsid "$T/sandbox" --display $D "$W" -- bash "$W/scripts/inner.sh" "$W" -config "$W/vicerc" +confirmonexit \
  -remotemonitor \
  -kernal "$W/roms/kernal-901227-03.bin" -basic "$W/roms/basic-901226-01.bin" -chargen "$W/roms/chargen-901225-01.bin" \
  -dos1541 "$W/roms/dos1541-325302-01+901229-05.bin" -drive8type 1541 -drive8truedrive -sound -sounddev dummy \
  -joydev2 2 -keyset $EXTRA -autostart "$DISK:${PRG:-loader}" >vice.log 2>&1 </dev/null &
echo $! >vice.pid
