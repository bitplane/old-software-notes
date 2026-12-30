[ "$1" = reopen.py ] || c1541 -format "data,01" d64 $PWD/disk/data.d64 >/dev/null 2>&1
W=$PWD
printf '[Version]\nConfigVersion=3.9\n' >vicerc
xplus4 -config $W/vicerc -default +confirmonexit -kernal $W/roms/kernal-318004-05.bin -basic $W/roms/basic-318006-01.bin \
  -functionlo $W/roms/3plus1-317053-01.bin -functionhi $W/roms/3plus1-317054-01.bin \
  -dos1541 "$W/roms/dos1541-325302-01+901229-05.bin" -drive8type 1541 -drive8truedrive +sound -8 $W/disk/data.d64 \
  -speed 100 +warp -binarymonitor -binarymonitoraddress ip4://127.0.0.1:6502 -autostartprgmode 1 -autostart $W/disk/cad.prg >vice.log 2>&1 &
v=$!; timeout ${T:-500} python3 -u "$@"; sleep 1; kill $v 2>/dev/null; sleep .3
