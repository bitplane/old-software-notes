#!/bin/bash
SHOP=${SHOP:?set SHOP to the workshop folder}
W=$HOME/work/myhouse
mkdir -p $W/unpack $W/drawings; bash $W/scripts/x.sh
export WINEPREFIX=$W/wp WINEDLLOVERRIDES="winemenubuilder.exe,winebrowser.exe=d;mscoree,mshtml=" DISPLAY=:114
$SHOP/tools/sandbox --display 114 $W -- sh -c 'wineboot -i; wineserver -w' >$W/wineboot.log 2>&1
find $WINEPREFIX/drive_c/users -type l -print | while IFS= read -r l; do rm "$l"; mkdir "$l"; done
rm -f $WINEPREFIX/dosdevices/z:
ls -l $WINEPREFIX/dosdevices; wine --version
ln -sfn ../../unpack "$WINEPREFIX/dosdevices/d:"; ln -sfn ../../drawings "$WINEPREFIX/dosdevices/e:"
