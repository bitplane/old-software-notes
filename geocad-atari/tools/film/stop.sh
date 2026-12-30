#!/bin/bash
# tools/box bash stop.sh [all] - quit the Hatari started by start.sh (all: its Xvfb too)
W=${WORK:?set WORK to the scratch folder}; cd $W || exit 1
[ -p hatari.fifo ] && timeout 3 bash -c 'echo "hatari-shortcut quit" > hatari.fifo'; sleep 2
kill -- -$(cat hatari.pid) 2>/dev/null
[ "$1" = all ] && kill $(cat xvfb.pid) 2>/dev/null
true
