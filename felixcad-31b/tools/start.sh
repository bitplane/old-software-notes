# run with: tools/box bash .../s/start.sh   - Xvfb + openbox + FelixCAD on hidden display :104
S=$(cd "$(dirname "$0")" && pwd); W=$(dirname $S); N=${N:-104}
if ! xdotool -display :$N getmouselocation >/dev/null 2>&1; then
  setsid Xvfb :$N -screen 0 1024x768x24 -nolisten tcp >$W/xvfb.log 2>&1 & echo $! > $W/xvfb.pid; sleep 1
  DISPLAY=:$N setsid openbox >$W/openbox.log 2>&1 & echo $! > $W/openbox.pid; sleep 1
fi
setsid ${SHOP:-$HOME/tmp/oldcad-data}/tools/sandbox --display $N --user ${PREFIXUSER:-$(id -un)} $W -- env W=$W DESK=${DESK-} bash $S/run.sh >$W/wine.log 2>&1 &
echo $! > $W/sandbox.pid; sleep ${1:-12}
DISPLAY=:$N xdotool search --name . getwindowname %@ 2>/dev/null | grep -v '^$' | sort | uniq -c
