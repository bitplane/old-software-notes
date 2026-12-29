# in the box: start the design program in the sandbox.  run.sh [EXE] [win]
# Default RP-DGS.exe in a Wine virtual desktop; "win" as second argument runs it as a plain window.
W=$HOME/work/richpeace-garment-cad
export WINEPREFIX=$W/${PFX:-wine} WINEDEBUG=${WDBG:--all}
desk="explorer /desktop=rp,1280x960"; [ "${2-}" = win ] && desk=
setsid ~/oldcad-data/tools/sandbox --display 112 $W -- sh -c 'cd "$WINEPREFIX/drive_c/Richpeace CAD V8" && wine $2 "$1"; wineserver -w' sh "${1:-RP-DGS.exe}" "$desk" >$W/run.log 2>&1 </dev/null &
echo "run $!" >> $W/pids
