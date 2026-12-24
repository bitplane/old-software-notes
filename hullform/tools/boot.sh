#!/bin/bash
# boot.sh FOLDER [seconds] - on the emulator machine: runs a DOS PC with C: = FOLDER on hidden display :301, until ./stop is made or the time is up.
# CYCLES sets the speed (25000 is a 486DX2 or so); AUTO is DOS commands to start with, split by ;
cd $HOME/tmp/hullform-learn; . ./hidden-display.sh; export DISPLAY=:301; rm -f stop; mkdir -p shots
xdpyinfo -display :301 >/dev/null 2>&1 && { echo "display :301 is already in use"; exit 1; }
Xvfb :301 -screen 0 1440x1000x24 & X=$!; hidden_ready 301 || { kill $X; exit 1; }
A=(); IFS=';' read -ra C <<< "$AUTO"; for c in "${C[@]}"; do A+=(-c "$c"); done
nice dosbox-x -conf $PWD/hf.conf -set "cpu cycles=fixed ${CYCLES:-25000}" -c "mount c $PWD/$1" -c "c:" "${A[@]}" > dosbox.log 2>&1 & U=$!
echo "$X $U" > pids; t=0
while kill -0 $U 2>/dev/null && [ ! -e stop ] && [ $t -lt ${2:-3600} ]; do
  [ $t -lt 8 ] && w=$(xdotool search --onlyvisible --pid $U 2>/dev/null | head -1) && [ -n "$w" ] && { xdotool windowmove $w 0 0; xdotool windowfocus $w; echo $w > win; }; sleep 1; t=$((t+1)); done
kill -CONT $U 2>/dev/null; kill $U; sleep 1; kill -9 $U 2>/dev/null; kill $X; : > pids
