W=$1; cd "$W" || exit 1
python3 -I $W/scripts/relay.py $W/kb.fifo >>relay.log 2>&1 &
exec x64sc -config $W/vicerc +confirmonexit -remotemonitor -remotemonitoraddress ip4://127.0.0.1:6510 \
  -kernal $W/roms/kernal-901227-03.bin -basic $W/roms/basic-901226-01.bin -chargen $W/roms/chargen-901225-01.bin \
  -dos1541 "$W/roms/dos1541-325302-01+901229-05.bin" -drive8type 1541 -drive8truedrive +sound \
  -VICIIfilter 0 -VICIIaspectmode 0 +VICIIdsize -joydev2 2 -keyset -iecdevice4 -device4 1 -pr4drv ascii -pr4output text -pr4txtdev 0 -prtxtdev1 "$W/print.txt" -autostart "$W/cadgem.d64:cad gem"
