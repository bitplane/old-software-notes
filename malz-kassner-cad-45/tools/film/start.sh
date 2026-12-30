#!/bin/bash
# tools/box bash .../tools/start.sh : Xvfb :354 + openbox + the program in the sandbox (no network)
W=$(cd "$(dirname "$0")/.." && pwd); SHOP=${SHOP:?workshop root}; N=354
export DISPLAY=:$N
if ! timeout 5 xdotool getmouselocation >/dev/null 2>&1; then
  setsid timeout 14400 Xvfb :$N -screen 0 1152x648x24 -nolisten tcp -extension MIT-SHM >$W/xvfb.log 2>&1 < /dev/null & echo $! > $W/xvfb.pid; sleep 2
  setsid timeout 14400 openbox >$W/openbox.log 2>&1 < /dev/null & echo $! > $W/openbox.pid; sleep 1
fi
env WINEPREFIX="$W/wp" WINEDEBUG=-all LANG=de_DE.UTF-8 LC_ALL=de_DE.UTF-8 WINEDLLOVERRIDES="winebrowser.exe=d;winemenubuilder.exe=d;mscoree,mshtml=" \
  setsid timeout 14400 "$SHOP/tools/sandbox" --display $N --user ${WINUSER:-user} "$W" -- env W_="$W" bash "$W/tools/inner.sh" >"$W/wine.log" 2>&1 < /dev/null &
echo $! >"$W/sandbox.pid"
