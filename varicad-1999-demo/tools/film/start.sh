. "$(dirname "$0")/env.sh"; cd ${SHOP:?}
export DISPLAY=:$D
if ! [ -S /tmp/.X11-unix/X$D ]; then
  setsid Xvfb :$D -screen 0 1280x720x24 -nolisten tcp >$J/xvfb.log 2>&1 & echo $! > $J/xvfb.pid; sleep 2
  setsid openbox >$J/openbox.log 2>&1 & echo $! > $J/openbox.pid; sleep 1
fi
setsid tools/sandbox --display $D $J -- bash -c 'cd "$WINEPREFIX/drive_c/VariCAD" && wine "C:\\Program Files (x86)\\VariCAD\\bin\\varicad.exe"; wineserver -w' >$J/vc.log 2>&1 &
echo $! > $J/vc.pid
sleep ${WAIT:-14}
W=$(xdotool search --onlyvisible --name VariCAD | head -1)
xdotool windowsize $W 1270 690; sleep 1; xdotool windowsize $W 1280 ${H:-712}; sleep 1
xdotool windowmove $W 0 0; sleep 1
xdotool mousemove 640 360
import -window root $J/sh/start.png
