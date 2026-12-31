#!/bin/bash
# bg.sh CMD...  x.sh in the background, waits up to 100 s for the end; the emulator is frozen between calls
W=~/work/dynacadd-atari; cd $HOME/tmp/oldcad-data
rm -f $W/run/x.done; (tools/pause -r oc-film-dynacadd-atari >/dev/null; ~/work/dynacadd-atari/tools/mybox TMO=${TMO:-900} AVI=${AVI:-probe.avi} bash $W/tools/${S:-x.sh} "$@" > $W/run/x.log 2>&1; echo "exit $?" >> $W/run/x.log; tools/pause oc-film-dynacadd-atari >/dev/null; touch $W/run/x.done) >/dev/null 2>&1 &
for i in $(seq 100); do [ -f $W/run/x.done ] && break; sleep 1; done; tail -5 $W/run/x.log
