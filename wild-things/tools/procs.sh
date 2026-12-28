#!/bin/sh
# procs.sh - list the processes that belong to our own wine prefix (id, age, command).
. "$(dirname "$(readlink -f "$0")")/env.sh"
for p in $(pgrep -u "$(id -u)" -f 'wine|\.exe'); do
    tr '\0' '\n' < "/proc/$p/environ" 2>/dev/null | grep -qx "WINEPREFIX=$WINEPREFIX" && ps -o pid=,etime=,args= -p "$p"
done
exit 0
