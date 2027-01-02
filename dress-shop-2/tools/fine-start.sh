# start.sh [CONF]: DOSBox-X on hidden display :562. Run in the box.
J=oc-data-dress-shop-2; W=$HOME/tmp/$J; SHOP=${SHOP:?workshop folder}; D=562
. $SHOP/shared/tools/hidden-display.sh
if ! xdpyinfo -display :$D >/dev/null 2>&1; then
  setsid Xvfb :$D -screen 0 1024x768x24 -nolisten tcp >$W/xvfb.log 2>&1 &
  echo $! > $W/xvfb.pid
fi
hidden_ready $D || exit 1
cd $W
setsid $SHOP/tools/sandbox --display $D $W -- dosbox-x -conf $W/${1:-dosbox.conf} -fastlaunch -nomenu >$W/dosbox.log 2>&1 &
echo $! > $W/dosbox.pid
sleep 6
DISPLAY=:$D import -window root $W/shots/start.png
$SHOP/tools/pause $J >/dev/null
