# start hidden display 181 (in the box)
export DISPLAY=:181
if ! xdpyinfo >/dev/null 2>&1; then
 setsid Xvfb :181 -screen 0 1280x960x24 >$HOME/tmp/oc-learn-watt/xvfb.log 2>&1 & echo $! > $HOME/tmp/oc-learn-watt/xvfb.pid
 sleep 2
 setsid openbox >$HOME/tmp/oc-learn-watt/openbox.log 2>&1 & echo $! > $HOME/tmp/oc-learn-watt/openbox.pid
 sleep 1
fi
