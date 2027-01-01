#!/bin/bash
# run.sh MACRO NAMES - in the box: starts DOS on hidden display :544, runs c/DC25/MAC/MACRO.MAC with the program,
# takes a picture at each WAIT (NAMES, comma separated; the last one is the macro's end), then closes the PC.
W=~/work/dancad3d; cd $W
unset WAYLAND_DISPLAY WAYLAND_SOCKET
Xvfb :544 -screen 0 1440x960x24 >/dev/null 2>&1 & X=$!
for i in $(seq 50); do xdpyinfo -display :544 >/dev/null 2>&1 && break; sleep .3; done
xdpyinfo -display :544 >/dev/null 2>&1 || { echo no display; kill $X; exit 1; }
SDL_VIDEODRIVER=x11 SDL_AUDIODRIVER=dummy "${SHOP:?set SHOP to the workshop folder}"/tools/sandbox --display 544 $W -- dosbox-x -conf $W/work/dc.conf -set "cpu cycles=fixed ${CYCLES:-200000}" -c "mount c $W/c" -c "c:" -c "cd \\DC25" -c "DANCAD3D MAC\\$1.MAC" > work/dosbox.log 2>&1 & U=$!
python3 -B -I work/cap.py "$2" $U; r=$?
kill $U; sleep 1; kill -9 $U 2>/dev/null; kill $X; exit $r
