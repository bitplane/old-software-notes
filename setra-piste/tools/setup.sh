# start the hidden display and window manager; make the Wine prefix if there is none
. "$(dirname "$0")/env.sh"; H=$(dirname "$(readlink -f "$0")")
mkdir -p "$W/shots"
if ! DISPLAY=:$D xdotool getmouselocation >/dev/null 2>&1; then
  setsid Xvfb :$D -screen 0 1024x768x24 >"$W/xvfb.log" 2>&1 & echo $! >"$W/xvfb.pid"; sleep 1
  DISPLAY=:$D setsid openbox >"$W/openbox.log" 2>&1 & echo $! >"$W/openbox.pid"
fi
if [ ! -d "$W/wine/drive_c" ]; then bash "$H/wine.sh" wineboot -i >"$W/wineboot.log" 2>&1; bash "$H/wine.sh" wineserver -w; fi
