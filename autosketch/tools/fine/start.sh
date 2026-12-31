W=~/work/autosketch-data; export DISPLAY=:411
[ -e /tmp/.X11-unix/X411 ] || { setsid Xvfb :411 -screen 0 1024x768x24 -nolisten tcp -extension MIT-SHM >$W/xvfb.log 2>&1 & echo $! >$W/xvfb.pid; sleep 1; setsid openbox >$W/openbox.log 2>&1 & echo $! >$W/openbox.pid; sleep 1; }
if command -v cupsd >/dev/null || [ -x /usr/sbin/cupsd ]; then RUN="bash $W/cups/cupsd.sh"; else echo NOCUPS; RUN="bash $W/sh2/nocups.sh"; fi
WINEPREFIX=$W/pfx WINEDEBUG=-all setsid ${OLDCAD_DATA:-..}/tools/sandbox --display 411 --user draft $W -- $RUN >$W/app.log 2>&1 & echo $! >$W/app.pid
sleep ${1:-25}
import -window root $W/shots2/start.png
kill -STOP $(p(){ echo $1; for c in $(pgrep -P $1); do p $c; done; }; p $(cat $W/app.pid))
