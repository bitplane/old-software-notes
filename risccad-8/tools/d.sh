# d.sh CMD... - wake the paused emulator, drive it (a.py commands), pause it again. Run in the box.
. "$(dirname "$0")/env.sh"; cd $W; export N
p=$(cat emu.pid); [ -n "$p" ] || { echo "not running"; exit 1; }
kill -CONT -- -$p; trap 'kill -STOP -- -$p' EXIT
timeout 500 python3 tools/${P:-a}.py "$@"
