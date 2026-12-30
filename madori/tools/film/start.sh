#!/bin/bash
# start the program on hidden display :320, no window manager. usage: start.sh [wait]
export PATH=/opt/wine-stable/bin:$PATH
W=${WORK:?set WORK to the work folder}
export DISPLAY=:320
if [ ! -S /tmp/.X11-unix/X320 ]; then
  setsid Xvfb :320 -screen 0 1024x768x${DEPTH:-24} -nolisten tcp >$W/xvfb.log 2>&1 & echo $! > $W/xvfb.pid; sleep 2
fi
setsid ${PIN:+taskset -c $PIN} ~/oldcad-data/tools/sandbox --display 320 $W -- env -i HOME=$W/home USER=user DISPLAY=:320 LANG=ja_JP.UTF-8 LC_ALL=ja_JP.UTF-8 WINEPREFIX=$W/wp WINEDEBUG=${DBG:--all} WINEDLLOVERRIDES=winebrowser.exe,winemenubuilder.exe=d,mscoree,mshtml= PATH=/opt/wine-stable/bin:/usr/bin:/bin bash -c 'cd wp/drive_c/madori && wine mdrwin.exe; wineserver -w' </dev/null >$W/wine.log 2>&1 &
echo $! > $W/wine.pid
sleep ${1:-12}
