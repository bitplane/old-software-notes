#!/bin/bash
# run in the box, after x.sh: start AllyFreeware 3.6 on :111, no network; ids in scripts/app.pid
S=~/oldcad-data/tools/sandbox; W=${ALLY_WORK:-$HOME/work/allycad}
export WINEPREFIX=$W/prefix WINEDEBUG=-all
setsid $S --display 111 $W -- bash -c 'export WINEDLLOVERRIDES="winemenubuilder.exe,winebrowser.exe=d;mscoree,mshtml="
cd "$WINEPREFIX/drive_c/Program Files (x86)/Knowledge Base Software/AllyFreeware36" && wine AllyFreeware.exe; wineserver -w' >$W/scripts/app.log 2>&1 &
echo "sandbox $!" >$W/scripts/app.pid
