# up.sh [init]
. $(dirname $0)/env.sh
S=~/oldcad-data/tools/sandbox
if ! xdotool getdisplaygeometry >/dev/null 2>&1; then setsid Xvfb :$N -screen 0 1024x768x24 -nolisten tcp -extension MIT-SHM >$W/xvfb.log 2>&1 & echo $! > $W/xvfb.pid; sleep 1; fi
if [ "$1" = init ]; then $S --display $N $W -- bash $W/scripts/wine.sh init >$W/init.log 2>&1; mkdir -p $W/wp/drive_c/hama $W/wp/drive_c/t; cp -r $W/unpack/. $W/wp/drive_c/hama/; echo init done; exit; fi
setsid $S --display $N $W -- bash $W/scripts/wine.sh >$W/wine.log 2>&1 &
echo $! > $W/sandbox.pid; echo up $!
