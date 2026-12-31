W=~/work/autosketch-data; export DISPLAY=:230
[ -e /tmp/.X11-unix/X230 ] && { echo display in use; exit 1; }
setsid Xvfb :230 -screen 0 1024x768x24 -nolisten tcp -extension MIT-SHM >$W/xvfb.log 2>&1 & echo $! >$W/xvfb.pid
sleep 1
setsid openbox >$W/openbox.log 2>&1 & echo $! >$W/openbox.pid
sleep 1
WINEPREFIX=$W/pfx WINEDEBUG=-all setsid ${OLDCAD_DATA:-..}/tools/sandbox --display 230 --user draft $W -- bash -c 'wine "$1/disc/SETUP.EXE"; wineserver -w' _ $W >$W/setup.log 2>&1 & echo $! >$W/app.pid
sleep 50
import -window root $W/shots/01.png
