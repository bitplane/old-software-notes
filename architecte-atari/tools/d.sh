#!/bin/bash
# tools/box bash d.sh CMD...  wakes our paused Hatari, runs drive.py, pauses it again (the machine is shared).
W=${ARC_WORK:-$HOME/work/architecte-atari}; H=$(dirname "$(readlink -f "$0")")
p=$(cat $W/run/hatari.pid); kill -CONT -- -$p
python3 -I $H/drive.py "$@"
kill -STOP -- -$p
