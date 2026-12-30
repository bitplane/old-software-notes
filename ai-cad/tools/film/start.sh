#!/usr/bin/env bash
# Inside tools/box: timeout 120 bash start.sh  -> AI-CAD in DOSBox-X (PC-98) on hidden display :N, framebuffer in $W/fb
W=${W:?work folder}; N=${N:-351}; R=${R:?workshop folder}; D=$W/scripts; export DISPLAY=:$N
bash $D/stop.sh
source $R/shared/tools/hidden-display.sh
if ! xdpyinfo -display ":$N" >/dev/null 2>&1; then
  mkdir -p $W/fb
  setsid nohup Xvfb ":$N" -screen 0 800x600x24 -nolisten tcp -noreset -fbdir $W/fb >"$W/xvfb.log" 2>&1 & echo $! > "$W/xvfb.pid"
  hidden_ready "$N" || exit 1
  setsid nohup openbox >"$W/openbox.log" 2>&1 & echo $! > "$W/openbox.pid"
fi
hidden_ready "$N" || exit 1
[ -n "${KEEP-}" ] || cp $W/unpack/xyz.dat $W/c/xyz.dat
sed "s#@W@#$W#" $D/pc98.conf > $W/run.conf
setsid nohup nice -n -0 $R/tools/sandbox --display $N $W -- timeout ${LIFE:-90m} dosbox-x -conf $W/run.conf -nomenu \
  -c "mount c $W/c" -c 'c:' -c 'mouse' -c 'setkeys' -c "${CMD:-ai}" >"$W/dosbox.log" 2>&1 &
echo $! > "$W/dosbox.pid"
for i in $(seq 60); do sleep 1; xdotool search --onlyvisible --name PC98 >/dev/null 2>&1 && break; done
sleep 3; xdotool search --onlyvisible --name PC98 getwindowgeometry
