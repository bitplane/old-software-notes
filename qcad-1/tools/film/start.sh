# tools/box bash start.sh : hidden display :355 (1280x720) + openbox + QCad 1.4.7 with woody's libraries, no network
W=$(cd "$(dirname "$0")/.." && pwd); N=355; SHOP=${SHOP:?workshop root}
. $SHOP/shared/tools/hidden-display.sh
if ! xdpyinfo -display :$N >/dev/null 2>&1; then
  setsid timeout 14400 Xvfb :$N -screen 0 1280x720x24 -nolisten tcp -extension MIT-SHM >$W/run/xvfb.log 2>&1 </dev/null & echo $! >$W/run/xvfb.pid
  hidden_ready $N || exit 1
  DISPLAY=:$N setsid timeout 14400 openbox >$W/run/openbox.log 2>&1 </dev/null & echo $! >$W/run/openbox.pid; sleep 1
fi
cp $W/tools/qcad.conf $W/home/.qcad/qcad.conf
setsid timeout 14400 bwrap --unshare-all --new-session --bind $W/root / --proc /proc --dev /dev --tmpfs /tmp \
  --ro-bind /tmp/.X11-unix /tmp/.X11-unix --bind $W/home /home/user --bind $W/draw /draw \
  --clearenv --setenv DISPLAY :$N --setenv HOME /home/user --setenv USER user --setenv LANG C --setenv LD_LIBRARY_PATH /usr/X11R6/lib:/usr/lib:/lib \
  --setenv PATH /usr/bin:/bin --chdir /draw -- /usr/bin/qcad "$@" >$W/run/qcad.log 2>&1 </dev/null &
echo $! >$W/run/qcad.pid
for i in $(seq 40); do sleep .5; DISPLAY=:$N xdotool search --onlyvisible --name QCad >/dev/null 2>&1 && break; done; sleep 2
