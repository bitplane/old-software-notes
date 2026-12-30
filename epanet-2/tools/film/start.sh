# Xvfb and EPANET (run inside tools/box)
W=$(cd "$(dirname "$0")/.." && pwd); cd "$W"; mkdir -p take shots
. "$(cat ws)/shared/tools/hidden-display.sh"
xdpyinfo -display :317 >/dev/null 2>&1 || { setsid Xvfb :317 -screen 0 1024x576x24 -nolisten tcp -extension MIT-SHM >xvfb.log 2>&1 </dev/null & echo $! >xvfb.pid; }
hidden_ready 317
setsid scripts/wine.sh bash -c 'cd "prefix/drive_c/Program Files (x86)/EPANET2" && wine explorer /desktop=ep,1024x576 Epanet2w.exe; wineserver -w' >run.log 2>&1 </dev/null & echo $! >run.pid
