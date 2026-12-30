# in the box: quit any running Hatari of ours, start a fresh one, wait for BeckerCAD
W=${FILM_WORK:?set FILM_WORK to the work folder}
if [ -p hatari.fifo ] && [ -e /tmp/.X11-unix/X294 ]; then timeout 3 sh -c 'echo "hatari-shortcut quit" > hatari.fifo'; sleep 4; fi
rm -f $W/guest/v129/drawings.st
B=${OLDCAD_DATA:?}/programs/cad-3d/setup
LD_LIBRARY_PATH=$B/root/usr/lib/x86_64-linux-gnu $B/root/usr/bin/hmsa $W/guest/v129/drawings.st DS >/dev/null
setsid $W/tools/run.sh >run.log 2>&1 &
sleep 20
export DISPLAY=:294; N=$(xdotool search --onlyvisible --name Hatari); xdotool windowmove $N 0 0 windowfocus $N; sleep 1
import -window root -crop 640x400+0+0 shots/now.png
