# step.sh STEP... : continue the emulator, run drive.py, pause it again (pids: those under fsuae.pid only)
W=$(cd "$(dirname "$0")" && pwd)
tree(){ echo "$1"; for c in $(ps -o pid= --ppid "$1"); do tree "$c"; done; }
P=$(tree "$(cat "$W/fsuae.pid")")
kill -CONT $P 2>/dev/null
timeout 150 python3 -I "$W/drive.py" "${XD:-568}" "$@"
kill -STOP $P 2>/dev/null
