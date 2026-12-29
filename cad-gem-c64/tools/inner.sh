# runs inside the sandbox (no network outside it): the relay and VICE share one loopback
W=$1; cd "$W" || exit 1
python3 -I $W/scripts/relay.py $W/kb.fifo >>relay.log 2>&1 &
exec x64sc -config $W/vicerc +confirmonexit -remotemonitor -remotemonitoraddress ip4://127.0.0.1:6510 \
  -kernal $W/roms/kernal-901227-03.bin -basic $W/roms/basic-901226-01.bin -chargen $W/roms/chargen-901225-01.bin \
  -dos1541 "$W/roms/dos1541-325302-01+901229-05.bin" -drive8type 1541 -drive8truedrive +sound \
  -joydev2 2 -keyset -autostart "$W/cadgem.d64:cad gem"
