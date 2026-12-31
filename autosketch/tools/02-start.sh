W=~/work/autosketch-data; export DISPLAY=:230
[ -e /tmp/.X11-unix/X230 ] || { setsid Xvfb :230 -screen 0 1024x768x24 -nolisten tcp -extension MIT-SHM >$W/xvfb.log 2>&1 & echo $! >$W/xvfb.pid; sleep 1; setsid openbox >$W/openbox.log 2>&1 & echo $! >$W/openbox.pid; sleep 1; }
WINEPREFIX=$W/pfx WINEDEBUG=-all setsid ${OLDCAD_DATA:-..}/tools/sandbox --display 230 --user draft $W -- bash $W/cups/cupsd.sh >$W/app.log 2>&1 & echo $! >$W/app.pid
sleep ${1:-20}
import -window root $W/shots/start.png
kill -STOP $(p(){ echo $1; for c in $(pgrep -P $1); do p $c; done; }; p $(cat $W/app.pid))
