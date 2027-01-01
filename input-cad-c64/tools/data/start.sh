D=452 W=~/work/input-cad-c64; cd "$W" || exit 1
[ -S /tmp/.X11-unix/X$D ] || { setsid Xvfb :$D -screen 0 1024x768x24 -nolisten tcp >xvfb.log 2>&1 </dev/null & echo $! >xvfb.pid; sleep 1.5
  DISPLAY=:$D setsid openbox >openbox.log 2>&1 </dev/null & echo $! >openbox.pid; sleep 1; }
printf '%s\n' '[Version]' ConfigVersion=3.9 '' '[C64SC]' >vicerc
rm -f scripts/mon.sock
LANG=C.UTF-8 setsid "$WORKSHOP/tools/sandbox" --display $D "$W" -- bash $W/scripts/inner.sh -config $W/vicerc +confirmonexit -remotemonitor -remotemonitoraddress ip4://127.0.0.1:6510 \
  -kernal $W/roms/kernal-901227-03.bin -basic $W/roms/basic-901226-01.bin -chargen $W/roms/chargen-901225-01.bin \
  -dos1541 "$W/roms/dos1541-325302-01+901229-05.bin" -drive8type 1541 -drive8truedrive +sound \
  -autostart "$W/prog.d64:cad v4/*" >vice.log 2>&1 </dev/null &
echo $! >vice.pid
