#!/bin/bash
# boot.sh - starts the hidden display and a window manager, and makes the Wine prefix the first time
. ~/tmp/cad-vantage-learn/tools/env.sh; mkdir -p box/tmp shots
[ -S /tmp/.X11-unix/X241 ] || { nice setsid Xvfb :241 -screen 0 1024x768x24 -nolisten tcp </dev/null >xvfb.log 2>&1 & echo $! > xvfb.pid; }
hidden_ready 241 || exit 1
[ -d box/pfx9 ] || { mkdir box/pfx9; box /opt/wine-stable/bin/wine wineboot -i >boot.log 2>&1; box /opt/wine-stable/bin/wineserver -w; }
[ -L box/pfx9/dosdevices/z: ] && rm box/pfx9/dosdevices/z:
for l in box/pfx9/drive_c/users/*/*; do [ -L "$l" ] && { rm "$l"; mkdir "$l"; }; done
mkdir -p box/pfx9/drive_c/cadv; cp -n orig/* box/pfx9/drive_c/cadv/
ls -la box/pfx9/dosdevices box/pfx9/drive_c box/pfx9/drive_c/users/*
