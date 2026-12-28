#!/bin/sh
# run.sh 'C:\path\program.exe' [args] - start a Windows program on the hidden display, in a 1024x768 Wine
# virtual desktop, in the background. Prints the id of the box; log in $WORK/run.log.
. "$(dirname "$(readlink -f "$0")")/env.sh"
D="$(dirname "$(readlink -f "$0")")"
setsid "$D/box.sh" wine explorer /desktop=cad,1024x768 "$@" > "$WORK/run.log" 2>&1 < /dev/null &
echo $! | tee "$WORK/wine.pid"
