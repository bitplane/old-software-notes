#!/bin/bash
# hidden display :198, openbox, then mdrwin.exe from its own folder
set -u
export PATH=/opt/wine-stable/bin:$PATH
W=~/work/madori
export DISPLAY=:198 LANG=ja_JP.UTF-8 LC_ALL=ja_JP.UTF-8 WINEPREFIX=$W/wp WINEDEBUG=${DBG:--all}
export WINEDLLOVERRIDES="win87em,win87em.dll,win87em.dll16=n;mscoree,mshtml="
if [ ! -S /tmp/.X11-unix/X198 ]; then
  setsid Xvfb :198 -screen 0 1024x768x24 -nolisten tcp >$W/xvfb.log 2>&1 & echo $! > $W/xvfb.pid; sleep 2
  setsid openbox >$W/openbox.log 2>&1 & echo $! > $W/openbox.pid; sleep 1
fi
setsid "${WORKSHOP:?set to the workshop folder}"/tools/sandbox --display 198 $W -- env -i HOME=$W/home USER=user DISPLAY=:198 LANG=ja_JP.UTF-8 LC_ALL=ja_JP.UTF-8 WINEPREFIX=$W/wp WINEDEBUG=${DBG:--all} WINEDLLOVERRIDES=winebrowser.exe,winemenubuilder.exe=d PATH=/opt/wine-stable/bin:/usr/bin:/bin bash -c 'cd wp/drive_c/madori && wine mdrwin.exe; wineserver -w' >$W/wine.log 2>&1 &
echo $! > $W/wine.pid
sleep ${1:-10}
DISPLAY=:198 xdotool search --onlyvisible --name . 2>/dev/null | while read i; do echo "$i $(xdotool getwindowname $i)"; xdotool getwindowgeometry $i | tail -2; done
DISPLAY=:198 import -window root $W/shots/${2:-start}.png
