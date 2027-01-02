W=${W:?set W to the work folder}; SHOP=${SHOP:?set SHOP to the workshop folder}; D=${D:-540}
export DISPLAY=:$D
[ -S /tmp/.X11-unix/X$D ] || { setsid Xvfb :$D -screen 0 1024x768x24 -extension MIT-SHM >$W/xvfb.log 2>&1 & echo $! >$W/xvfb.pid; sleep 1; setsid openbox >$W/ob.log 2>&1 & echo $! >$W/ob.pid; sleep 1; }
xdotool mousemove 512 400
setsid $SHOP/tools/sandbox --display $D $W -- dosbox-x -conf $W/dosbox2.conf >$W/dosbox.log 2>&1 & echo $! >$W/dosbox.pid
sleep 8; import -window root $W/shots/start540.png
list(){ echo $1; local c; for c in $(ps -o pid= --ppid $1); do list $c; done; }
kill -STOP $(list $(cat $W/dosbox.pid))
