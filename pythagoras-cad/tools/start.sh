# start.sh - start Xvfb + openbox if needed, then Pythagoras in the sandbox (run with tools/box timeout 120 bash)
. "$(dirname "$0")/env.sh"; cd $W; . $S/shared/tools/hidden-display.sh
if ! DISPLAY=:$DISPNO timeout 5 xdpyinfo >/dev/null 2>&1; then
  setsid Xvfb :$DISPNO -screen 0 1024x768x24 -nolisten tcp >xvfb.log 2>&1 </dev/null & echo $! > xvfb.pid
  hidden_ready $DISPNO || exit 1
  DISPLAY=:$DISPNO setsid openbox >openbox.log 2>&1 </dev/null & echo $! > openbox.pid
fi
setsid $S/tools/sandbox --display $DISPNO $W -- bash -c 'rm -f "$WINEPREFIX/dosdevices/z:"; cd "$WINEPREFIX/drive_c/draw"; wine "C:\Program Files (x86)\Pythagoras\pythagoras.exe"; wineserver -w' >wine.log 2>&1 </dev/null &
echo $! > session.pid; echo session $!; sleep ${1:-25}
export DISPLAY=:$DISPNO; for i in $(timeout 10 xdotool search --onlyvisible --name .); do echo "$i | $(xdotool getwindowname $i) | $(xdotool getwindowgeometry $i | tail -2 | tr '\n' ' ')"; done; import -window root shots/start.png
