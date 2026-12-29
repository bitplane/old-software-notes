#!/bin/bash
# inside box: start the hidden display and the sandbox server. Settings: A8_DISPLAY, W (work folder), SHOP (workshop)
W=${W:-$HOME/work/anim8or}; D=${A8_DISPLAY:-258}; SHOP=${SHOP:-~/oldcad-data}
if ! DISPLAY=:$D xdotool getdisplaygeometry >/dev/null 2>&1; then setsid Xvfb :$D -screen 0 1024x768x24 -nolisten tcp >$W/xvfb.log 2>&1 < /dev/null & echo $! > $W/xvfb.pid; sleep 1; fi
setsid $SHOP/tools/sandbox --display $D $W -- bash $W/t/server.sh > $W/server.log 2>&1 < /dev/null &
echo $! > $W/sandbox.pid; sleep 1; echo up xvfb=$(cat $W/xvfb.pid) sandbox=$(cat $W/sandbox.pid)
