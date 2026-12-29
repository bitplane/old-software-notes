#!/bin/sh
# shot.sh NAME: save the guest's screen as WORK/shots/NAME.png
W=${WORK:-$HOME/tmp/oc-try-my-pattern-designer}; D=$(dirname "$(readlink -f "$0")")
exec python3 -I "$D/mon.py" "$W/vm/mon.sock" "shot $W/shots/${1:?name}.png"
