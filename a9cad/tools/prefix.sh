# make the private Wine prefix: no Z: drive, no links into a home folder
S=${OLDCAD_DATA:-..}/tools/sandbox; cd ~/work/a9cad
export WINEPREFIX=~/work/a9cad/wineprefix WINEDEBUG=-all
export WINEDLLOVERRIDES="winemenubuilder.exe,winebrowser.exe=d;mscoree,mshtml="
$S --display 110 ~/work/a9cad -- sh -c 'wineboot -i; wineserver -w'
find "$WINEPREFIX/drive_c/users" -type l | while read -r l; do rm "$l"; mkdir "$l"; done
rm -f "$WINEPREFIX/dosdevices/z:"
ls -l "$WINEPREFIX/dosdevices"; find "$WINEPREFIX/drive_c/users" -type l | wc -l
