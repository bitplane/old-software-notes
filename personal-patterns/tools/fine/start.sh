#!/bin/bash
# start.sh : hidden display :483, openbox, and the Deluxe demo in the sandbox. Run with tools/box.
W=~/work/personal-patterns
if ! xdpyinfo -display :483 >/dev/null 2>&1; then
  setsid Xvfb :483 -screen 0 1024x768x24 -nolisten tcp -extension GLX -extension MIT-SHM >$W/xvfb.log 2>&1 < /dev/null &
  echo $! > $W/xvfb.pid; sleep 2
  DISPLAY=:483 setsid openbox >$W/openbox.log 2>&1 < /dev/null &
  echo $! > $W/openbox.pid; sleep 1
fi
cat > $W/run.sh <<'E2'
export WINEPREFIX=$1/wine WINEDEBUG=-all CUPS_SERVER=/nonexistent
cd "$WINEPREFIX/drive_c"; wine reg add 'HKCU\Software\Wine\X11 Driver' /v GrabPointer /d N /f
cd "$WINEPREFIX/drive_c"; wine reg add 'HKCU\Software\Wine\X11 Driver' /v UseEGL /d N /f
cd "$WINEPREFIX/drive_c/Program Files (x86)/PersonalPatterns/Personal Patterns 4 Deluxe Demo" || exit 1
wine "PP4 Deluxe Demo.exe"
wineserver -k
E2
W2=$W
cd $W
setsid $HOME/tmp/oldcad-data/tools/sandbox --display 483 ${PPUSER:+--user $PPUSER} $W -- bash $W/run.sh $W >$W/wine-run.log 2>&1 < /dev/null &
echo $! > $W/sandbox.pid
sleep ${1:-25}
DISPLAY=:483 import -window root $W/shots/start.png
