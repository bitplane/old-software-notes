# in the box: down.sh [x]  : ends the program (by process id); with x also the display
. $(dirname "$0")/env.sh
if [ -f $W/sandbox.pid ]; then p=$(tree $(cat $W/sandbox.pid)); kill -CONT $p 2>/dev/null; kill $p 2>/dev/null; sleep 2; kill -9 $p 2>/dev/null; rm $W/sandbox.pid; fi
[ "$1" = x ] && [ -f $W/xvfb.pid ] && { kill $(cat $W/xvfb.pid); rm $W/xvfb.pid; }
echo down
