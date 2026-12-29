# inside the sandbox: relay and VICE share one loopback
W=$1; cd "$W" || exit 1
python3 -I $W/scripts/relay.py $W/kb.fifo >>relay.log 2>&1 &
exec xplus4 -config $W/vicerc +confirmonexit -remotemonitor -remotemonitoraddress ip4://127.0.0.1:6510 \
  -kernal $W/roms/kernal-318004-05.bin -basic $W/roms/basic-318006-01.bin \
  -functionlo $W/roms/3plus1-317053-01.bin -functionhi $W/roms/3plus1-317054-01.bin \
  -dos1541 "$W/roms/dos1541-325302-01+901229-05.bin" -drive8type 1541 -drive8truedrive +sound \
  -8 $W/disk/data.d64 $(cat $W/extra.args 2>/dev/null) -autostartprgmode 1 -autostart $W/disk/cad.prg
