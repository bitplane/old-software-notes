W=$PWD
x64sc -default -model ntsc -kernal $W/roms/kernal-901227-03.bin -basic $W/roms/basic-901226-01.bin -chargen $W/roms/chargen-901225-01.bin \
  -dos1541 "$W/roms/dos1541-325302-01+901229-05.bin" -drive8type 1541 -drive8truedrive -attach8ro -8 $W/prog.g64 \
  -drive9type 1541 -drive9truedrive +virtualdev9 -9 $W/data.d64 \
  -keymap 0 +sound +confirmonexit -speed 100 +warp -binarymonitor -binarymonitoraddress ip4://127.0.0.1:6502 >vice.log 2>&1 &
v=$!; python3 -u "$@"; sleep 1; kill $v 2>/dev/null; sleep .3
