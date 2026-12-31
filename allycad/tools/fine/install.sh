#!/bin/bash
# in the box, after x.sh: wine prefix and silent install (once)
W=~/work/allycad; S=$(readlink -f $W/shop)/tools/sandbox
export WINEPREFIX=$W/prefix WINEDEBUG=-all
mkdir -p $W/prefix/drive_c/inst $W/prefix/drive_c/drawings; cp $W/unpack/ACF36_Setup.exe $W/prefix/drive_c/inst/
$S --display 1361 $W -- bash -c 'export WINEDLLOVERRIDES="winemenubuilder.exe,winebrowser.exe=d;mscoree,mshtml="
wineboot -i; wineserver -w
find "$WINEPREFIX/drive_c/users" -type l | while IFS= read -r l; do rm -- "$l" && mkdir -- "$l"; done
rm -f -- "$WINEPREFIX/dosdevices/z:"
wine "C:\\inst\\ACF36_Setup.exe" /VERYSILENT /SUPPRESSMSGBOXES /NORESTART /SP- "/LOG=C:\\inst\\install.log"
wineserver -w'; echo installed
