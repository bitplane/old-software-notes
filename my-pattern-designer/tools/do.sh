#!/bin/sh
# do.sh CMD...: drive the guest, e.g.  do.sh "click 56 130" "wait 5"   (commands: see mon.py)
W=${WORK:-$HOME/tmp/oc-try-my-pattern-designer}; D=$(dirname "$(readlink -f "$0")")
exec python3 -I "$D/mon.py" "$W/vm/mon.sock" "$@"
