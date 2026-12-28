#!/bin/sh
# start.sh - start the printer and the program and go on to the main screen (needs xvfb.sh and install.sh).
. "$(dirname "$(readlink -f "$0")")/env.sh"
[ -S "$WORK/work/cups/sock" ] && lpstat -d >/dev/null 2>&1 || "$TOOLS/cups.sh" start > /dev/null 2>&1
P="$WINEPREFIX/drive_c/WGWildThings"
RUNDIR="$P" "$TOOLS/run.sh" 'C:\WGWildThings\WildThings.exe' > /dev/null
sleep 14; "$TOOLS/ui.sh" click 510 223; sleep 6; "$TOOLS/ui.sh" shot main
