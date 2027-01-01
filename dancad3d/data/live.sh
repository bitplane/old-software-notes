# live.sh MACRO - in the box: a PC that stays, for driving by keys. pids in work/pids
W=~/work/dancad3d; cd $W
unset WAYLAND_DISPLAY WAYLAND_SOCKET
setsid Xvfb :544 -screen 0 1440x960x24 >/dev/null 2>&1 & X=$!
for i in $(seq 50); do xdpyinfo -display :544 >/dev/null 2>&1 && break; sleep .3; done
SDL_VIDEODRIVER=x11 SDL_AUDIODRIVER=dummy setsid "${SHOP:?set SHOP to the workshop folder}"/tools/sandbox --display 544 $W -- dosbox-x -conf $W/work/dc.conf -set "cpu cycles=fixed 100000" -c "mount c $W/c" -c "c:" -c "cd \\DC25" -c "DANCAD3D MAC\\$1.MAC" > work/dosbox.log 2>&1 & U=$!
echo $X $U > work/pids
for i in $(seq 30); do sleep 1; for w in $(DISPLAY=:544 xdotool search --onlyvisible --name . 2>/dev/null); do DISPLAY=:544 xdotool windowmove $w 0 0 windowfocus $w 2>/dev/null; done; [ $i -gt 12 ] && break; done
