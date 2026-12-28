#!/bin/sh
# dos.sh install|work - start DOSBox-X (Windows 3.1) from $WORK/win31/C on the hidden display, in the
# background; "install" runs Windows Setup unattended, "work" starts Windows. Process id in $WORK/dosbox.pid.
# Stop it with: dos.sh stop   (only the noted process)
. "$(dirname "$(readlink -f "$0")")/env.sh"
D="$(dirname "$(readlink -f "$0")")"
case $1 in
 install|work)
  if ! { [ -f "$WORK/openbox.pid" ] && kill -0 "$(cat "$WORK/openbox.pid")" 2>/dev/null; }; then
    HOME="$WORK/win31" openbox > "$WORK/openbox.log" 2>&1 < /dev/null & echo $! > "$WORK/openbox.pid"; sleep 2
  fi
  hidden_ready "$DISP" || exit 1
  sed "s|WORKDIR|$WORK|g" "$D/dosbox-$1.conf" > "$WORK/win31/$1.conf"
  cd "$WORK/win31" || exit 1
  setsid env HOME="$WORK/win31" dosbox-x -conf "$WORK/win31/$1.conf" -nomenu > "$WORK/win31/dosbox.log" 2>&1 < /dev/null &
  echo $! | tee "$WORK/dosbox.pid"
  [ $1 = work ] && { sleep 10; xdotool mousemove 402 344 click 1; sleep 1; };;   # capture the mouse
 stop) p=$(cat "$WORK/dosbox.pid" 2>/dev/null); case $(ps -o args= -p "$p" 2>/dev/null) in dosbox-x*"$WORK/win31/"*) kill "$p"; echo stopped "$p";; esac;;
 *) sed -n '2,5p' "$0";;
esac
