#!/bin/bash
# run in the box: start hidden display :111 and openbox; ids go to scripts/x.pids
W=${ALLY_WORK:-~/work/allycad}
. ${OLDCAD_DATA:-..}/shared/tools/hidden-display.sh
if xdpyinfo -display :111 >/dev/null 2>&1; then echo ":111 already up"; exit 0; fi
setsid Xvfb :111 -screen 0 1024x768x24 -nolisten tcp >$W/scripts/xvfb.log 2>&1 & echo "Xvfb $!" >$W/scripts/x.pids
hidden_ready 111 || exit 1
DISPLAY=:111 setsid openbox >$W/scripts/openbox.log 2>&1 & echo "openbox $!" >>$W/scripts/x.pids
