# d.sh CMD... - wake the paused emulator, drive it (a.py commands), pause it again. Run in the box.
. "$(dirname "$0")/env.sh"; cd $W; export N
p=$(cat emu.pid); [ -n "$p" ] || { echo "not running"; exit 1; }
exec 9>d.lock; flock 9; python3 $SHOP/tools/pause -r $(basename $W) >/dev/null; trap "python3 $SHOP/tools/pause $(basename $W) >/dev/null" EXIT
timeout 5000 python3 -u tools/${P:-a}.py "$@"
