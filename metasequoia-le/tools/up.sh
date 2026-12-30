# in the box: up.sh [file]  : starts the hidden display and the program, then pauses it
. $(dirname "$0")/env.sh
if ! xdotool getdisplaygeometry >/dev/null 2>&1; then setsid Xvfb :$D -screen 0 1024x768x24 -nolisten tcp >$W/xvfb.log 2>&1 & echo $! > $W/xvfb.pid; sleep 1; fi
setsid $S --display $D $W -- bash $W/tools/run-mq.sh "$1" >$W/mq.log 2>&1 &
echo $! > $W/sandbox.pid; sleep ${UPWAIT:-6}
import -window root $W/shots/up.png; pause
echo up xvfb=$(cat $W/xvfb.pid) sandbox=$(cat $W/sandbox.pid)
