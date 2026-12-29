# once, in the box: run the maker's installer. Needs x-up.sh, prefix.sh and winxp.sh first, and
# A9CADV2Setup.exe copied to wineprefix/drive_c/inst/ (the prefix has no Z: drive).
# Then click: Next, OK (cleanupa9caddll.dll not found), "I accept", Next x3, Install, Finish.
S=~/oldcad-data/tools/sandbox; W=$HOME/work/a9cad
export WINEPREFIX=$W/wineprefix WINEDEBUG=-all
export WINEDLLOVERRIDES="winemenubuilder.exe,winebrowser.exe=d;mscoree,mshtml="
setsid $S --display 110 $W -- sh -c 'cd "$WINEPREFIX/drive_c/inst" && wine explorer /desktop=a9,1024x768 "C:\\inst\\A9CADV2Setup.exe"; wineserver -w' >$W/run.log 2>&1 &
echo $! > $W/run.pid
