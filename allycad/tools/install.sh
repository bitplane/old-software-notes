#!/bin/bash
# run in the box, after x.sh: make a wine prefix and install AllyCAD into it (once)
S=~/oldcad-data/tools/sandbox; W=${ALLY_WORK:-$HOME/work/allycad}
export WINEPREFIX=$W/prefix WINEDEBUG=-all
mkdir -p $W/prefix/drive_c/inst $W/prefix/drive_c/drawings; cp $W/unpack/ACF36_Setup.exe $W/prefix/drive_c/inst/   # Z: is removed, so it must be inside C:
$S --display 111 $W -- bash -c 'export WINEDLLOVERRIDES="winemenubuilder.exe,winebrowser.exe=d;mscoree,mshtml="
wineboot -i; wineserver -w
find "$WINEPREFIX/drive_c/users" -type l | while IFS= read -r l; do rm -- "$l" && mkdir -- "$l"; done
rm -f -- "$WINEPREFIX/dosdevices/z:"
ls -l "$WINEPREFIX/dosdevices"
wine "C:\\inst\\ACF36_Setup.exe" /VERYSILENT /SUPPRESSMSGBOXES /NORESTART /SP- "/LOG=C:\\inst\\install.log"
wineserver -w'
