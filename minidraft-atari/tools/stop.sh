#!/bin/bash
# stop.sh [all] - stops the Hatari that start.sh started (by the id of its sandbox script); "all" also stops its Xvfb
W=${MD_WORK:-$HOME/tmp/oc-try-minidraft-atari}
[ -f $W/hatari.pid ] && kill $(cat $W/hatari.pid) 2>/dev/null; rm -f $W/hatari.pid; sleep 1
if [ "$1" = all ] && [ -f $W/xvfb.pid ]; then kill $(cat $W/xvfb.pid) 2>/dev/null; rm -f $W/xvfb.pid; fi
