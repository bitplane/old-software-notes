#!/bin/bash
# run in the box: wine-run.sh 'shell command', inside the sandbox (no network), own Wine prefix
S=${WORKSHOP:?set to the workshop folder}; W=$HOME/work/terramodel
exec $S/tools/sandbox --display 145 $W -- env WINEPREFIX=$W/wineprefix DISPLAY=:145 \
  WINEDLLOVERRIDES='winebrowser.exe=d;winemenubuilder.exe=d;mscoree=d;mshtml=d' WINEDEBUG=${WD:-$(cat $W/winedebug 2>/dev/null || echo -all)} bash -c "$1"
