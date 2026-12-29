# tools/box bash ex/start.sh [drive8.d64] [drive9.d64]
D=154 W=$HOME/work/geopaint-c64; cd "$W" || exit 1
A=${1:-$W/ex/boot.d64} B=${2:-$W/ex/apps.d64}
[ -S /tmp/.X11-unix/X$D ] || { setsid Xvfb :$D -screen 0 1024x768x24 -nolisten tcp >xvfb.log 2>&1 & echo $! >xvfb.pid; sleep 1
  DISPLAY=:$D setsid openbox >openbox.log 2>&1 & echo $! >openbox.pid; sleep 1; }
printf '%s\n' '[Version]' ConfigVersion=3.9 '' '[C64SC]' KeySetEnable=1 KeySet1North=65455 KeySet1South=65450 \
  KeySet1West=65453 KeySet1East=65451 KeySet1Fire=65421 >vicerc
LANG=C.UTF-8 setsid ${OLDCAD:?set OLDCAD to the workshop folder}/tools/sandbox --display $D "$W" -- bash $W/ex/inner.sh -config $W/vicerc +confirmonexit \
  -directory "$W/vd/vice-3.9/data:\$\$" \
  -kernal $W/roms/kernal-901227-03.bin -basic $W/roms/basic-901226-01.bin -chargen $W/roms/chargen-901225-01.bin \
  -dos1541 "$W/roms/dos1541-325302-01+901229-05.bin" -drive8type 1541 -drive8truedrive -drive9type 1541 -drive9truedrive -8 $A -9 $B +sound \
  -iecdevice4 -device4 1 -pr4drv mps803 -pr4output graphics -pr4txtdev 0 \
  -remotemonitor -remotemonitoraddress ip4://127.0.0.1:6510 \
  -joydev1 2 -keyset -autostart "$A:geos" >vice.log 2>&1 </dev/null &
echo $! >vice.pid
