#!/bin/bash
# in the box, after x.sh: AllyCAD on :1361, no network; ids in scripts/app.pid
W=~/work/allycad; S=$(readlink -f $W/shop)/tools/sandbox
export WINEPREFIX=$W/prefix WINEDEBUG=-all
setsid $S --display 1361 $W -- bash -c 'export WINEDLLOVERRIDES="winemenubuilder.exe,winebrowser.exe=d;mscoree,mshtml="
cd "$WINEPREFIX/drive_c/Program Files (x86)/Knowledge Base Software/AllyFreeware36" && wine AllyFreeware.exe; wineserver -w' >$W/scripts/app.log 2>&1 &
echo "sandbox $!" >$W/scripts/app.pid
