#!/bin/bash
# boot.sh [seconds] - on $EMU_HOST: runs a DOS PC with C: = the folder c/ on hidden display :321, until ./stop is made or the time is up.
# A: is the folder disk/ (the archive as it came). CYCLES sets the speed (25000 is a 486DX2 or so); AUTO is DOS commands to start with, split by ;
cd $HOME/tmp/t-square-learn; . ./hidden-display.sh; export DISPLAY=:321; rm -f stop; mkdir -p shots
xdpyinfo -display :321 >/dev/null 2>&1 && { echo "display :321 is already in use"; exit 1; }
Xvfb :321 -screen 0 1440x960x24 & X=$!; hidden_ready 321 || { kill $X; exit 1; }
A=(); IFS=';' read -ra C <<< "$AUTO"; for c in "${C[@]}"; do A+=(-c "$c"); done
nice dosbox-x -conf $PWD/ts.conf -set "cpu cycles=fixed ${CYCLES:-25000}" -c "mount c $PWD/c -freesize 20" -c "mount a $HOME/tmp/t-square-learn/disk -t floppy" -c "c:" "${A[@]}" > dosbox.log 2>&1 & U=$!
echo "$X $U" > pids; t=0
while kill -0 $U 2>/dev/null && [ ! -e stop ] && [ $t -lt ${1:-3600} ]; do
  [ $t -lt 8 ] && w=$(xdotool search --onlyvisible --pid $U 2>/dev/null | head -1) && [ -n "$w" ] && { xdotool windowmove $w 0 0; xdotool windowfocus $w; }; sleep 1; t=$((t+1)); done
kill -CONT $U; kill $U; sleep 1; kill -9 $U 2>/dev/null; kill $X; echo > pids
