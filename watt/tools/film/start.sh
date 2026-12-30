# Xvfb :379 and WATT in a Wine virtual desktop (run inside tools/box)
W=$(cd "$(dirname "$0")/.." && pwd); cd "$W"; mkdir -p take shots
WS=$(cat ws); . $WS/shared/tools/hidden-display.sh
xdpyinfo -display :379 >/dev/null 2>&1 || { setsid Xvfb :379 -screen 0 1024x576x24 -nolisten tcp -extension MIT-SHM >xvfb.log 2>&1 </dev/null & echo $! >xvfb.pid; }
hidden_ready 379
setsid timeout 3600 $WS/tools/sandbox --display 379 $W -- env WINEPREFIX=$W/prefix WINEDEBUG=-all bash -c 'cd "prefix/drive_c/Program Files (x86)/Heron/WattDemo" && wine explorer /desktop=wt,1024x576 Watt.exe; wineserver -w' >run.log 2>&1 </dev/null & echo $! >run.pid
sleep 8; DISPLAY=:379 import -window root shots/start.png
