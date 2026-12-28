#!/bin/sh
# stop.sh [all] - end Wine in this work folder (wineserver -k inside the box, then the noted box by its id);
# "all" also stops our DOSBox-X,
# window manager, print server and Xvfb, each by its id.
. "$(dirname "$(readlink -f "$0")")/env.sh"
D="$(dirname "$(readlink -f "$0")")"
timeout 20 "$D/box.sh" wineserver -k 2>/dev/null
sleep 2
if [ -f "$WORK/wine.pid" ]; then
    p=$(cat "$WORK/wine.pid"); case $(ps -o args= -p "$p" 2>/dev/null) in bwrap*"$BOX"*) kill "$p";; esac
fi
if [ "$1" = all ]; then
    "$D/dos.sh" stop
    p=$(cat "$WORK/openbox.pid" 2>/dev/null); [ -n "$p" ] && [ -r "/proc/$p/environ" ] && tr '\0' '\n' < "/proc/$p/environ" | grep -qx "HOME=$WORK/win31" && kill "$p"
    "$D/cups.sh" stop
    p=$(cat "$WORK/xvfb.pid" 2>/dev/null); case $(ps -o args= -p "$p" 2>/dev/null) in "Xvfb :$DISP "*) kill "$p";; esac
fi
