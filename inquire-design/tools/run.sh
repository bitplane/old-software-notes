#!/bin/bash
# run.sh LOG 'COMMANDS' : run wine commands sandboxed (no network) on :121, in the background
cd ~/work/inquire-design
. ${SHOP:?set SHOP to the workshop folder}/shared/tools/hidden-display.sh
. scripts/env.sh
log=$1; shift
setsid ${SHOP:?set SHOP to the workshop folder}/tools/sandbox --display 121 ~/work/inquire-design -- sh -c "$*; wineserver -w" >$log 2>&1 &
echo $! >>pids.sandbox
