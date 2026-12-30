#!/bin/bash
# inside tools/box: stop the emulator this work folder started ("all": the X server too)
W=$FILM_WORK
kill_tree(){ local p; for p in $(ps -o pid= --ppid $1); do kill_tree $p; done; [ "$(cat /proc/$1/comm 2>/dev/null)" = dosbox-x ] && kill $1; }
P=$(cat $W/dosbox.pid); kill_tree $P; sleep 1; kill $P 2>/dev/null
if [ "$1" = all ]; then kill $(cat $W/xvfb.pid) 2>/dev/null; fi
true
