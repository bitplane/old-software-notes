# start A9CAD (or restart it): tools/box bash ~/work/a9cad/scripts/start.sh
# needs x-up.sh first. Runs in Wine on hidden display :110, sandboxed, no network.
S=~/oldcad-data/tools/sandbox; W=$HOME/work/a9cad
export WINEPREFIX=$W/wineprefix WINEDEBUG=-all
export WINEDLLOVERRIDES="winemenubuilder.exe,winebrowser.exe=d;mscoree,mshtml="
setsid $S --display 110 $W -- sh -c 'cd "$WINEPREFIX/drive_c/Program Files (x86)/A9Tech/A9CAD" && wine explorer /desktop=a9,1024x768 a9cad.exe; wineserver -w' >$W/run.log 2>&1 &
echo $! > $W/run.pid; echo started $!
