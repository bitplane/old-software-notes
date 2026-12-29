#!/bin/bash
# tools/box timeout 60 bash run.sh [PROGRAM-ARGS]  : start ArchiCAD (default) under Wine in the sandbox, no network
W=${WORK:-$HOME/tmp/oc-learn-archicad-5-demo}; DPY=${DPY:-178}
SHOP=${SHOP:-$(cd "$(dirname "$0")/../../../../.." && pwd)}
[ $# -gt 0 ] || set -- 'C:\ArchiCAD 5.NEW\ArchiCAD.exe'
export WINEPREFIX=$W/wine WINEDEBUG=-all LANG=pl_PL.UTF-8 LC_ALL=pl_PL.UTF-8
setsid $SHOP/tools/sandbox --display $DPY $W -- bash -c 'wine "$@"; wineserver -w' bash "$@" >$W/scripts/run.log 2>&1 </dev/null &
echo "sandbox pid $!" | tee -a $W/scripts/sandbox.pids
