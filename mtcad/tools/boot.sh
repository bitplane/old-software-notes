#!/bin/bash
# boot.sh - starts the hidden display and window manager; makes the Wine prefix the first time
. ~/tmp/mtcad-learn/tools/env.sh; mkdir -p box/tmp shots loc
[ -d loc/ja_JP.UTF-8 ] || localedef -i ja_JP -f UTF-8 loc/ja_JP.UTF-8
[ -S /tmp/.X11-unix/X481 ] || { nice setsid Xvfb :481 -screen 0 1100x800x24 -nolisten tcp </dev/null >xvfb.log 2>&1 & echo $! > xvfb.pid; }
hidden_ready 481 || exit 1
[ -f wm.pid ] && kill -0 $(cat wm.pid) 2>/dev/null || { nice setsid openbox --sm-disable </dev/null >wm.log 2>&1 & echo $! > wm.pid; }
[ -f box/$PF/system.reg ] || { mkdir -p box/$PF; timeout 150 bash -c '. ~/tmp/mtcad-learn/tools/env.sh; box /opt/wine-stable/bin/wine wineboot -i' >boot.log 2>&1; timeout 40 bash -c '. ~/tmp/mtcad-learn/tools/env.sh; box /opt/wine-stable/bin/wineserver -w'; }
[ -L box/$PF/dosdevices/z: ] && rm box/$PF/dosdevices/z:
for l in box/$PF/drive_c/users/*/*; do [ -L "$l" ] && { rm "$l"; mkdir "$l"; }; done
ls -la box/$PF/dosdevices box/$PF/drive_c; ls loc
