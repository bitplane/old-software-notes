#!/usr/bin/env bash
# Inside tools/box:  tools/box timeout 100 bash start.sh [drive.sh items...]
# (Re)starts AI-CAD in DOSBox-X (PC-98) on hidden display :N (default 183) and captures the mouse.
# Uses $W/c (unpacked archive + PC-98 mouse.com + setkeys.com) and copies of these scripts in $W/scripts.
W=${W:-$HOME/tmp/oc-learn-ai-cad}; N=${N:-183}; R=~/oldcad-data; D=$W/scripts; export DISPLAY=:$N
bash $D/stop.sh
source $R/shared/tools/hidden-display.sh
if ! xdpyinfo -display ":$N" >/dev/null 2>&1; then
  setsid nohup Xvfb ":$N" -screen 0 800x600x24 -nolisten tcp -noreset >"$W/xvfb.log" 2>&1 & echo $! > "$W/xvfb.pid"
  hidden_ready "$N" || exit 1
  setsid nohup openbox >"$W/openbox.log" 2>&1 & echo $! > "$W/openbox.pid"
fi
hidden_ready "$N" || exit 1
[ -f $W/unpack/xyz.dat ] && cp $W/unpack/xyz.dat $W/c/xyz.dat   # a leftover view state can leave the screen black
sed "s#@W@#$W#" $D/pc98.conf > $W/run.conf
setsid nohup $R/tools/sandbox --display $N $W -- timeout ${LIFE:-40m} dosbox-x -conf $W/run.conf -nomenu \
  -c "mount c $W/c" -c 'c:' -c 'mouse' -c 'setkeys' ${PRE:+-c "$PRE"} -c 'ai' >"$W/dosbox.log" 2>&1 &
echo $! > "$W/dosbox.pid"
sleep ${WAIT:-7}
bash $D/drive.sh to:300,200 click s0.5 "$@"
