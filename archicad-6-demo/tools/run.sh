#!/bin/bash
# tools/box timeout 60 bash run.sh [PROGRAM-ARGS]  : start ArchiCAD (default) under Wine in the sandbox, no network
W=${WORK:-$HOME/tmp/oc-learn-archicad-6-demo}; DPY=${DPY:-178}
SHOP=${SHOP:-$(cd "$(dirname "$0")/../../../../.." && pwd)}
[ $# -gt 0 ] || set -- "${ACEXE:-C:\\ArchiCAD 6.0 Demo\\ArchiCAD.exe}"
export WINEPREFIX=$W/wine WINEDEBUG=-all
setsid $SHOP/tools/sandbox --display $DPY $W -- bash -c 'wine "$@"; wineserver -w' bash "$@" >$W/scripts/run.log 2>&1 </dev/null &
echo "sandbox pid $!" | tee -a $W/scripts/sandbox.pids
