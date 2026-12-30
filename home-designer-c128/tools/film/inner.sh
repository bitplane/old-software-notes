W=$PWD
[ "$1" = reopen.py ] || [ -n "$KEEPDISK" ] || c1541 -format "my house,hd" d64 $W/disk/data.d64 >/dev/null 2>&1
printf '[Version]\nConfigVersion=3.9\n' >vicerc
x128 -config $W/vicerc -directory $W/vicedata -40col \
  -basiclo $W/roms/basic-4000.318018-02.bin -basichi $W/roms/basic-8000.318019-02.bin -kernal $W/roms/kernal.318020-03.bin \
  -drive8type 1571 -drive8truedrive -drive9type 1571 -drive9truedrive -8 $W/disk/run.d64 -9 $W/disk/data.d64 \
  -controlport2device 37 +confirmonexit +sound -speed 100 +warp -binarymonitor -binarymonitoraddress ip4://127.0.0.1:6502 -autostart $W/disk/run.d64 >vice.log 2>&1 &
v=$!; timeout 1400 python3 -u "$@"; sleep 1; kill $v 2>/dev/null; sleep .3
