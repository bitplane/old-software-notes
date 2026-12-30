#!/bin/bash
W=~/work/t-cad-y-atari; cd $W
[ -p hatari.fifo ] && timeout 3 bash -c 'echo "hatari-shortcut quit" > hatari.fifo'; sleep 2
kill -- -$(cat hatari.pid) 2>/dev/null
[ "$1" = all ] && kill $(cat xvfb.pid) 2>/dev/null
true
