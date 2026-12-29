#!/bin/bash
: "${WS:?set WS to the workshop folder}"
# start the hidden display (run inside tools/box)
. $WS/shared/tools/hidden-display.sh
W=$HOME/tmp/oc-try-epanet-2
setsid Xvfb :135 -screen 0 1024x768x24 -nolisten tcp >$W/xvfb.log 2>&1 & echo $! >$W/xvfb.pid
hidden_ready 135
