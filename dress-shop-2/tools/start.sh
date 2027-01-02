# Start DOSBox-X with Dress Shop 2 on hidden display $D. Run in the box:
#   tools/box timeout 90 bash ~/work/dress-shop-2/scripts/start.sh
J=${JOB:-oc-try-dress-shop-2}; W=$HOME/tmp/$J; SHOP=${SHOP:?workshop folder}; D=${D:-530}
. $SHOP/shared/tools/hidden-display.sh
if ! xdpyinfo -display :$D >/dev/null 2>&1; then
  setsid Xvfb :$D -screen 0 1024x768x24 -nolisten tcp >$W/xvfb.log 2>&1 &
  echo $! > $W/xvfb.pid
fi
hidden_ready $D || exit 1
cd $W
setsid $SHOP/tools/sandbox --display $D $W -- dosbox-x -conf $W/dosbox.conf -fastlaunch -nomenu >$W/dosbox.log 2>&1 &
echo $! > $W/dosbox.pid
sleep 5
$SHOP/tools/pause $J
