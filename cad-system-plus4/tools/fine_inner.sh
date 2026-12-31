# in the sandbox: inner.sh W make|open NAME...
W=$1; shift; cd "$W" || exit 1
printf '[Version]\nConfigVersion=3.9\n' >vicerc
xplus4 -config $W/vicerc -remotemonitor -remotemonitoraddress ip4://127.0.0.1:6510 \
  -kernal $W/roms/kernal-318004-05.bin -basic $W/roms/basic-318006-01.bin \
  -functionlo $W/roms/3plus1-317053-01.bin -functionhi $W/roms/3plus1-317054-01.bin \
  -dos1541 "$W/roms/dos1541-325302-01+901229-05.bin" -drive8type 1541 -drive8truedrive +sound \
  -8 $W/disk/data.d64 -autostartprgmode 1 -autostart $W/disk/cad.prg >vice.log 2>&1 </dev/null &
E=$!
python3 -B -I $W/scripts/fine_drive.py $W "$@"
for i in 1 2 3 4 5 6; do kill -0 $E 2>/dev/null || break; sleep .5; done
kill $E 2>/dev/null
wait $E 2>/dev/null
true
