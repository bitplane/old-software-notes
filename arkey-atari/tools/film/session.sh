#!/bin/bash
# Invoke inside tools/box. The assigned display is :1550 unless ARKDISP is set.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
shop=$(cd "$here/../../../../.." && pwd)
notes=$here/../../notes/tools
export SHOP=$shop
export ARKDISP=${ARKDISP:-1550}
export W=${W:-~/work/arkey-atari}
case $ARKDISP in
    155[0-9]) ;;
    *) echo "Use the assigned hidden display range :1550 to :1559." >&2; exit 2;;
esac
case ${1:-} in
    start) exec bash "$notes/start.sh";;
    capture) shift; exec python3 "$here/capture.py" "$@";;
    stop) exec bash "$notes/stop.sh" all;;
    restart)
        bash "$notes/stop.sh"
        exec bash "$notes/start.sh"
        ;;
    *) echo "Usage: $0 {start|capture|stop|restart}" >&2; exit 2;;
esac
