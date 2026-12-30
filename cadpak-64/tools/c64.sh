#!/bin/bash
# tools/box bash ~/work/cadpak-64/scripts/c64-start.sh [disk.g64|d64 in the work folder] ["prg name"]
D=150 W=$HOME/work/cadpak-64; cd "$W" || exit 1
[ -S /tmp/.X11-unix/X$D ] || { setsid Xvfb :$D -screen 0 1024x768x24 -nolisten tcp >xvfb.log 2>&1 </dev/null & echo $! >xvfb.pid; sleep 1
  DISPLAY=:$D setsid openbox >openbox.log 2>&1 </dev/null & echo $! >openbox.pid; sleep 1; }
printf '%s\n' '[Version]' ConfigVersion=3.9 '' '[C64SC]' KeySetEnable=1 KeySet1North=65455 KeySet1South=65450 \
  KeySet1West=65453 KeySet1East=65451 KeySet1Fire=65421 >vicerc
LANG=C.UTF-8 setsid ${OLDCAD:-~/oldcad-data}/tools/sandbox --display $D "$W" -- x64sc -config $W/vicerc +confirmonexit \
  -kernal $W/roms/kernal-901227-03.bin -basic $W/roms/basic-901226-01.bin -chargen $W/roms/chargen-901225-01.bin \
  -dos1541 "$W/roms/dos1541-325302-01+901229-05.bin" -drive8type 1541 -drive8truedrive +sound \
  -drive9type 1541 -drive9truedrive -9 "$W/draw.d64" \
  -device4 1 -iecdevice4 -pr4drv raw -pr4output text -pr4txtdev 0 -prtxtdev1 "$W/print.raw" \
  -joydev2 2 -keyset -autostart "$W/${1:-s1.g64}${2:+:$2}" >vice.log 2>&1 </dev/null &
echo $! >vice.pid   # stop with Alt+Q in the window (saved files stay unclosed after a kill)
