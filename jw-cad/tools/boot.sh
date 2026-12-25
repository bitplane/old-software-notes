#!/bin/bash
# boot.sh [seconds] - on brett: runs a Japanese DOS/V PC with C: = the folder c/ on hidden display :441, until the file stop appears or the time is up. CYCLES sets the speed, AUTO the commands
cd $HOME/tmp/jw-cad-film; . ./hidden-display.sh; export DISPLAY=:441; [ -e stop ] && mv stop stop.old; mkdir -p shots
xdpyinfo -display :441 >/dev/null 2>&1 && { echo "display :441 is already in use"; exit 1; }
Xvfb :441 -screen 0 ${GEO:-1300x980}x24 -nolisten tcp & X=$!; hidden_ready 441 || { kill $X; exit 1; }
A=(); IFS=';' read -ra C <<< "$AUTO"; for c in "${C[@]}"; do A+=(-c "$c"); done
nice dosbox-x -conf $PWD/jw.conf -set "cpu cycles=fixed ${CYCLES:-25000}" -c "mount c $PWD/${CDIR:-cfilm}" -c "c:" "${A[@]}" > dosbox.log 2>&1 & U=$!
echo "$X $U" > pids; t=0
while kill -0 $U 2>/dev/null && [ ! -e stop ] && [ $t -lt ${1:-7200} ]; do
  [ $t -lt 8 ] && w=$(xdotool search --onlyvisible --pid $U 2>/dev/null | head -1) && [ -n "$w" ] && { xdotool windowmove $w 0 0; xdotool windowfocus $w; }; sleep 1; t=$((t+1)); done
kill -CONT $U; kill $U; sleep 1; kill -9 $U 2>/dev/null; kill $X; echo > pids
