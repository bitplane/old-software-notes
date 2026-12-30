# inside the sandbox: VICE (C64 PAL) with a binary monitor, a relay to its text monitor (to change disks), and the driver
cd ${W:?} || exit 1
python3 -I scripts/relay.py $W/kb.fifo >relay.log 2>&1 &
r=$!
x64sc -config $W/vicerc +confirmonexit -kernal $W/roms/kernal-901227-03.bin -basic $W/roms/basic-901226-01.bin -chargen $W/roms/chargen-901225-01.bin \
  -dos1541 "$W/roms/dos1541-325302-01+901229-05.bin" -drive8type 1541 -drive8truedrive -sounddev dummy -speed 1000 \
  -VICIIfilter 0 -controlport2device 37 -remotemonitor -remotemonitoraddress ip4://127.0.0.1:6510 \
  -binarymonitor -binarymonitoraddress ip4://127.0.0.1:6502 >vice-em.log 2>&1 &
v=$!
python3 -u em/gem.py "$@"
kill $v $r 2>/dev/null; sleep .5
