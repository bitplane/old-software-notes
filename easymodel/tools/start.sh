#!/bin/bash
# run as: tools/box bash ~/work/easymodel/scripts/start.sh
# SHOP = the workshop folder, D = hidden display number
SHOP=${SHOP:-~/oldcad-data}; D=${D:-118}; W=${W:-$HOME/work/easymodel}; cd $W || exit 1
. $SHOP/shared/tools/hidden-display.sh
if ! xdpyinfo -display :$D >/dev/null 2>&1; then
  setsid Xvfb :$D -screen 0 1024x768x24 -nolisten tcp >$W/xvfb.log 2>&1 & echo $! > $W/xvfb.pid
  hidden_ready $D || exit 1
  DISPLAY=:$D setsid openbox >$W/openbox.log 2>&1 & echo $! > $W/openbox.pid
fi
export WINEPREFIX=$W/wp WINEDEBUG=-all
export WINEDLLOVERRIDES="winemenubuilder.exe,winebrowser.exe=d;mscoree,mshtml="
if [ ! -d $W/wp ]; then
  $SHOP/tools/sandbox --display $D $W -- wineboot -i >$W/boot.log 2>&1
  find $W/wp/drive_c/users -type l -print | while read -r l; do rm -- "$l"; mkdir -- "$l"; done
  [ -L $W/wp/dosdevices/z: ] && rm $W/wp/dosdevices/z:
fi
mkdir -p $W/wp/drive_c/em
[ -f $W/wp/drive_c/em/Easymodel.exe ] || cp $W/unpack/app/* $W/wp/drive_c/em/
setsid $SHOP/tools/sandbox --display $D $W -- bash -c 'rm -f "$WINEPREFIX/dosdevices/z:"; cd "$WINEPREFIX/drive_c/em" && wine Easymodel.exe; wineserver -w' >$W/wine.log 2>&1 &
echo $! > $W/wine.pid
