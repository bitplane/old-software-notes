#!/bin/sh
# do.sh CMD... : drive the guest (commands: see mon.py). Run inside tools/box.
exec python3 -I "$(dirname "$0")/mon.py" "${LD_WORK:-$HOME/work/sierra-landdesigner}/vm/mon.sock" "$@"
