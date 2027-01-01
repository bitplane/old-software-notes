#!/bin/bash
# inside the sandbox: one Wine session with MegaCAD (or another of its programs) until killed
W=$PWD; export WINEPREFIX=$W/box/pfx2 LOCPATH=$W/box/loc LC_ALL=pl_PL.UTF-8 LANG=pl_PL.UTF-8 WINEARCH=win32 WINEDEBUG=-all LD_LIBRARY_PATH=$W/lib32
WB=$W/wine9/deb/opt/wine-stable/bin
rm -f "$WINEPREFIX/dosdevices/z:"
p=${1:-Wmega.Exe}
cd "$WINEPREFIX/drive_c/MEGA/$(dirname "$p")" || exit 1
$WB/wine explorer /desktop=mega,1024x768 "$(basename "$p")" > $W/fine/wine.log 2>&1
sleep 100000
