#!/bin/sh
# stop-vm.sh [now]: shut Windows down (Start > Shut Down), or with "now" just end this QEMU. Run inside tools/box.
W=${LD_WORK:-$HOME/work/sierra-landdesigner}; D=$(dirname "$(readlink -f "$0")")
[ -S "$W/vm/mon.sock" ] || { echo "not running"; exit 0; }
p=$(cat "$W/vm/sandbox.pid" 2>/dev/null)
if [ "$1" != now ]; then
  python3 -I "$D/mon.py" "$W/vm/mon.sock" "keys ctrl-esc" "wait 3" "keys u" "wait 6" "keys ret" >/dev/null 2>&1
  for _ in $(seq 60); do kill -0 "$p" 2>/dev/null || { echo "shut down"; exit 0; }; sleep 2; done
  echo "Windows did not power off; ending QEMU"
fi
python3 -I "$D/mon.py" "$W/vm/mon.sock" quit >/dev/null 2>&1; echo stopped
