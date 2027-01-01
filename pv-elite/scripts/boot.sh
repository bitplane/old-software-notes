#!/bin/bash
# boot.sh - starts hidden display :533 and DOSBox-X with PV Elite (c/PVDEMO); ids in ./pids (display, emulator). Run inside the box.
W=~/work/pv-elite; cd $W; . ./hidden-display.sh
: "${SHOP:?set SHOP to the folder that has tools/sandbox}"
xdpyinfo -display :533 >/dev/null 2>&1 || { setsid nohup Xvfb :533 -screen 0 1440x960x24 > xvfb.log 2>&1 < /dev/null & echo $! > xpid; hidden_ready 533 || exit 1; }
setsid nohup "$SHOP/tools/sandbox" --display 533 $W -- env SDL_VIDEODRIVER=x11 SDL_AUDIODRIVER=dummy dosbox-x -conf $W/pv.conf ${KBD:+-set "dos keyboardlayout=$KBD"} -c "mount c $W/c" -c "c:" -c "cd pvdemo" -c 'set pvelite=c:\pvdemo' ${KEYB:+-c "keyb $KEYB"} -c demo > dosbox.log 2>&1 < /dev/null &
S=$!; U=
for i in $(seq 50); do sleep .3; p=$S; while c=$(cat /proc/$p/task/$p/children 2>/dev/null); c=${c%% *}; [ -n "$c" ]; do p=$c; [ "$(cat /proc/$p/comm)" = dosbox-x ] && U=$p; done; [ -n "$U" ] && break; done
echo "$(cat xpid) $U" > pids; echo "$S" > spid
export DISPLAY=:533; sleep 2; w=$(xdotool search --onlyvisible --pid $U 2>/dev/null | head -1); [ -z "$w" ] && w=$(xdotool search --onlyvisible --name DOSBox | head -1); xdotool windowmove $w 0 0 windowfocus $w; sleep 4; cat pids
