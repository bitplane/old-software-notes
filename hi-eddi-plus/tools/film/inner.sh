# in the sandbox: VICE and the stepping script share one loopback.  inner.sh W script.py args
W=$1; cd $W; . $W/env.sh; export WORKD=$W; shift
x64sc -config $W/vicerc +confirmonexit -warp -binarymonitor -binarymonitoraddress ip4://127.0.0.1:6502 \
 -kernal $W/roms/kernal-901227-03.bin -basic $W/roms/basic-901226-01.bin -chargen $W/roms/chargen-901225-01.bin \
 -dos1541 "$W/roms/dos1541-325302-01+901229-05.bin" -drive8type 1541 -drive8truedrive -8 $W/disks/${DISK:-a.d64} +sound ${VOPT:-} >vice.log 2>&1 &
V=$!
python3 "$@"; R=$?; sleep 1; kill $V 2>/dev/null; exit $R
