#!/bin/bash
SHOP=${SHOP:?set SHOP to the workshop folder}
# tools/box bash run.sh WINDOWS-DIR EXE [args]  - start a program in wine, in the sandbox, on :114 (inside the box)
W=$HOME/work/myhouse
bash $W/scripts/x.sh
export WINEPREFIX=$W/wp WINEDLLOVERRIDES="winemenubuilder.exe,winebrowser.exe=d;mscoree,mshtml="
dir=$1; shift
setsid $SHOP/tools/sandbox --display 114 $W -- sh -c 'cd "$1" && shift && wine "$@"; wineserver -w' sh "$dir" "$@" >$W/run.log 2>&1 &
echo $! > $W/run.pid; echo started $!
