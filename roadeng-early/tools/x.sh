#!/bin/bash
# run in the box: hidden display :131 with openbox
W=${W:-$HOME/work/roadeng-early}
SHOP=${SHOP:-$(cd "$(dirname "$(readlink -f "$0")")/../../../../.." && pwd)}
[ -x "$SHOP/tools/sandbox" ] || { echo "set SHOP to the workshop folder" >&2; exit 1; }   # needed if this script is copied elsewhere
mkdir -p $W/out
. "$SHOP/shared/tools/hidden-display.sh"
setsid Xvfb :131 -screen 0 1024x768x24 -nolisten tcp >$W/out/xvfb.log 2>&1 &
echo "xvfb $!" >>$W/out/pids
hidden_ready 131 || exit 1
DISPLAY=:131 setsid openbox >$W/out/openbox.log 2>&1 &
echo "openbox $!" >>$W/out/pids
