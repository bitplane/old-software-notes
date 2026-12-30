# tools/box bash run.sh SCENE...   (W = work folder, SHOP = workshop folder)
export W=${W:?}; cd $W || exit 1
DISPLAY=:302 xdotool getmouselocation >/dev/null 2>&1 || { rm -f /tmp/.X11-unix/X302 /tmp/.X302-lock; setsid Xvfb :302 -screen 0 1024x768x24 -nolisten tcp >xvfb.log 2>&1 </dev/null & echo $! >xvfb.pid; sleep 2; }
[ -f openbox.pid ] && kill -0 $(cat openbox.pid) 2>/dev/null || { DISPLAY=:302 setsid openbox >openbox.log 2>&1 </dev/null & echo $! >openbox.pid; sleep 1; }
LANG=C.UTF-8 timeout ${T:-900} ${SHOP:?}/tools/sandbox --display 302 $W -- env W=$W bash em/inner.sh "$@"
