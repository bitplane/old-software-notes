# set the prefix to Windows XP (needed by the bundled MDAC 2.7 setup); run once, before installing
S=${OLDCAD_DATA:-..}/tools/sandbox; cd ~/work/a9cad/wineprefix/drive_c
export WINEPREFIX=~/work/a9cad/wineprefix WINEDEBUG=-all
export WINEDLLOVERRIDES="winemenubuilder.exe,winebrowser.exe=d;mscoree,mshtml="
$S --display 110 ~/work/a9cad -- sh -c "wine winecfg -v winxp; wineserver -w"
