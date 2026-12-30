# inside the sandbox: VICE and the stepping script share one loopback.  inner.sh W
W=$1; cd $W/out; export WORKD=$W
x64sc -config $W/vicerc +confirmonexit -warp -binarymonitor -binarymonitoraddress ip4://127.0.0.1:6502 \
 -directory "$W/vd/vice-3.9/data:\$\$" \
 -kernal $W/roms/kernal-901227-03.bin -basic $W/roms/basic-901226-01.bin -chargen $W/roms/chargen-901225-01.bin \
 -dos1541 "$W/roms/dos1541-325302-01+901229-05.bin" -drive8type 1541 -drive8truedrive -drive9type 1541 -drive9truedrive \
 -8 $W/disks/boot-run.d64 -9 $W/disks/paint-run.d64 +sound -joydev1 2 -keyset -autostart "$W/disks/boot-run.d64:geos" >$W/vice.log 2>&1 &
V=$!
timeout 3000 python3 -I $W/scripts/server.py >$W/server.log 2>&1; sleep 1; kill $V 2>/dev/null
