#!/bin/sh
# stop.sh [all] - end everything in this wine prefix (only this prefix); "all" also stops our Xvfb by its id.
. "$(dirname "$(readlink -f "$0")")/env.sh"
$ISOLATE wineserver -k 2>/dev/null
if [ "$1" = all ] && [ -f "$WORK/work/xvfb.pid" ]; then
    p=$(cat "$WORK/work/xvfb.pid"); case $(ps -o args= -p "$p") in "Xvfb :$DISP "*) kill "$p";; esac
fi
