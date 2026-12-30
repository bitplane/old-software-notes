# inside the sandbox: the key relay and VICE share one loopback
W=$1; cd "$W" || exit 1
python3 -I $W/scripts/relay.py $W/kb.fifo >>relay.log 2>&1 &
exec x128 -config $W/vicerc $(cat "$W/vice.extra" 2>/dev/null) -directory $W/vicedata -40col +confirmonexit +sound -remotemonitor -remotemonitoraddress ip4://127.0.0.1:6510 \
  -drive8type 1541 -drive8truedrive -drive9type 1541 -drive9truedrive -9 "$3" -joydev2 2 -keyset -autostart "$2"
