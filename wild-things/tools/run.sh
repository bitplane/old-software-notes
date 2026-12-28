#!/bin/sh
# run.sh WINDOWS_COMMAND... - start a program on the hidden display inside a 1024x768 wine
# virtual desktop, in the background. Prints the process id; log in $WORK/work/run.log.
. "$(dirname "$(readlink -f "$0")")/env.sh"
hidden_ready "$DISP" || exit 1
cd "${RUNDIR:-$WORK/work}" || exit 1
mkdir -p "$WORK/work/home"; export HOME="$WORK/work/home"   # anything wine launches sees an empty home
setsid $ISOLATE wine explorer /desktop=cad,1024x768 "$@" > "$WORK/work/run.log" 2>&1 < /dev/null &
echo $! | tee "$WORK/work/wine.pid"
