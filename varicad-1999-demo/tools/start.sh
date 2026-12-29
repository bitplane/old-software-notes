# start VariCAD 7.0-1.6 demo, working folder C:\VariCAD. start.sh [SECONDS_TO_WAIT] ; screenshot in $J/a.png
. "$(dirname "$0")/env.sh"
export DISPLAY=:$D
cd $SHOP
setsid tools/sandbox --display $D $J -- bash -c 'cd "$WINEPREFIX/drive_c/VariCAD" && wine "C:\\Program Files (x86)\\VariCAD\\bin\\varicad.exe"; wineserver -w' >$J/vc.log 2>&1 &
echo $! > $J/vc.pid
sleep ${1:-20}
W=$(xdotool search --onlyvisible --name VariCAD | head -1)
xdotool windowsize $W 1003 700; sleep 1; xdotool windowsize $W 1012 760; sleep 1   # else only one prompt line shows
xdotool windowmove $W 0 0   # and they would hang off the screen
sleep 1
import -window root $J/a.png
