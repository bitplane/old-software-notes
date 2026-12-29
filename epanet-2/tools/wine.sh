#!/bin/bash
: "${WS:?set WS to the workshop folder}"
# run a command with wine in the sandbox (no network); run this inside tools/box. usage: wine.sh PROGRAM [ARGS]
. $WS/shared/tools/hidden-display.sh
W=$HOME/tmp/oc-try-epanet-2
exec $WS/tools/sandbox --display 135 $W -- env WINEPREFIX=$W/prefix WINEDEBUG=-all \
  WINEDLLOVERRIDES="winemenubuilder.exe=d;winebrowser.exe=d;mscoree=d;mshtml=d" "$@"
