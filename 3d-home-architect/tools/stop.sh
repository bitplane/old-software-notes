#!/bin/bash
# stop the DOSBox-X we started, by pid
W=${OC_WORK:-~/work/3d-home-architect-11}
D=${OC_DISPLAY:-2732}
p=$(cat $W/dosbox.pid); kill $p 2>/dev/null
for i in $(seq 30); do kill -0 $p 2>/dev/null || break; sleep .2; done
kill -0 $p 2>/dev/null && echo "still running $p" || echo "stopped $p"
