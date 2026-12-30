#!/bin/bash
# Piste 5 on hidden display :349 (1024x768). tools/box bash start.sh
D=349; J=~/work/setra-piste; [ -d $J ] || J=~/work/setra-piste
P=$J
T=~/oldcad-data/tools
if ! DISPLAY=:$D timeout 10 xdotool getmouselocation >/dev/null 2>&1; then
  setsid Xvfb :$D -screen 0 1024x768x24 -extension MIT-SHM -nolisten tcp >$J/xvfb.log 2>&1 </dev/null & echo $! >$J/xvfb.pid; sleep 3
  DISPLAY=:$D setsid openbox >$J/openbox.log 2>&1 </dev/null & echo $! >$J/openbox.pid; sleep 1
fi
export WINEPREFIX=$P/wine WINEDLLOVERRIDES="winemenubuilder.exe=d;winebrowser.exe=d;mscoree,mshtml=" LANG=fr_FR.UTF-8 WINEDEBUG=-all
setsid timeout 5400 $T/sandbox --display $D "$P" -- bash -c 'wine reg add "HKCU\\Software\\Wine\\X11 Driver" /v GrabPointer /d N /f; mkdir -p "$WINEPREFIX/drive_c/routes"; cd "$WINEPREFIX/drive_c/Piste" && wine Piste.exe; wineserver -w' >$J/wine.log 2>&1 </dev/null &
echo $! >$J/app.pid
export DISPLAY=:$D
for i in $(seq 90); do sleep 1; n=$(timeout 5 xdotool search --onlyvisible --name '^Piste' | tail -1); [ -n "$n" ] && break; done
sleep 4; n=$(timeout 5 xdotool search --onlyvisible --name '^Piste' | tail -1)
wmctrl -i -r $n -b add,maximized_vert,maximized_horz 2>/dev/null || xdotool windowsize $n 1016 740 windowmove $n 0 0
sleep 2; xdotool getwindowgeometry $n; import -window root $J/shots/start.png
