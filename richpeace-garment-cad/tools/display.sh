# in the box: start hidden display :112 with openbox
W=$HOME/work/richpeace-garment-cad
. ${SHOP:?set SHOP to the workshop folder}/shared/tools/hidden-display.sh 2>/dev/null
setsid Xvfb :112 -screen 0 1280x960x24 -nolisten tcp >$W/xvfb.log 2>&1 </dev/null & echo "xvfb $!" >> $W/pids
sleep 1
DISPLAY=:112 setsid openbox >$W/openbox.log 2>&1 </dev/null & echo "openbox $!" >> $W/pids
sleep 1
