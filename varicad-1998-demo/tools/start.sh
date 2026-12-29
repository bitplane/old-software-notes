# start the VariCAD demo, working folder C:\VariCAD. start.sh [SECONDS] ; screenshot in $J/a.png
. "$(dirname "$0")/env.sh"
export DISPLAY=:$D
cd $SHOP
EXE=$(cd "$WINEPREFIX/drive_c" && find . -ipath '*varicad*' -iname varicad.exe | head -1 | sed 's|^\./||')
setsid tools/sandbox --display $D $J -- bash -c 'cd "$WINEPREFIX/drive_c/VariCAD" && wine "$WINEPREFIX/drive_c/'"$EXE"'"; wineserver -w' >$J/vc$V.log 2>&1 &
echo $! > $J/vc.pid
sleep ${1:-15}
W=$(xdotool search --onlyvisible --name VariCAD | head -1)
xdotool windowmove $W 0 0
sleep 1
import -window root $J/a.png
