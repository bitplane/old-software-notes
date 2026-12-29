# inside the sandbox: run FelixCAD on the X display, wait until wine ends
W=${W:-$HOME/..}; W=$(cd "$W" && pwd)
export WINEPREFIX=$W/wp WINEDEBUG=-all
cd $WINEPREFIX/drive_c/FELIX31/FCAD_BIN
if [ "${DESK-}" = 1 ]; then wine explorer /desktop=fc,1024x768 'C:\FELIX31\FCAD_BIN\felix31.exe'; else wine 'C:\FELIX31\FCAD_BIN\felix31.exe'; fi
wineserver -w
