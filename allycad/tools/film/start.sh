#!/bin/bash
# in the box, after x.sh: AllyCAD on :340 without network
S=$WORKSHOP/tools/sandbox; W=~/work/allycad
export WINEPREFIX=$W/prefix WINEDEBUG=-all
setsid $S --display 340 $W -- bash -c 'export WINEDLLOVERRIDES="winemenubuilder.exe,winebrowser.exe=d;mscoree,mshtml="
wine reg add "HKCU\\Software\\Wine\\X11 Driver" /v GrabPointer /t REG_SZ /d N /f
cd "$WINEPREFIX/drive_c/Program Files (x86)/Knowledge Base Software/AllyFreeware36" && wine AllyFreeware.exe; wineserver -w' >$W/scripts/app.log 2>&1 &
echo "sandbox $!" >$W/scripts/app.pid
