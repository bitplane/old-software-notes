#!/bin/bash
# hidden display :121 with a window manager, and our own wine prefix. Run in the box.
cd ~/work/inquire-design
. ${SHOP:?set SHOP to the workshop folder}/shared/tools/hidden-display.sh
setsid Xvfb :121 -screen 0 1280x1024x24 +extension GLX >xvfb.log 2>&1 &
echo $! >pids.xvfb
hidden_ready 121 || exit 1
DISPLAY=:121 setsid openbox >openbox.log 2>&1 &
echo $! >pids.openbox
