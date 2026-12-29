# run in the box: tools/box bash .../scripts/start-x.sh   (hidden display :119, then the sandbox session)
W=$(dirname "$(dirname "$(readlink -f "$0")")")   # the work folder: scripts are in W/scripts
SHOP=${SHOP:-$PWD}   # the workshop folder: run tools/box from there
. $SHOP/shared/tools/hidden-display.sh
mkdir -p $W/cmd
setsid Xvfb :119 -screen 0 1024x768x24 -nolisten tcp >$W/xvfb.log 2>&1 & echo $! >$W/xvfb.pid
hidden_ready 119 || exit 1
DISPLAY=:119 setsid openbox >$W/openbox.log 2>&1 & echo $! >$W/openbox.pid
export WINEPREFIX=$W/wineprefix WINEDEBUG=-all
export WINEDLLOVERRIDES='winemenubuilder.exe,winebrowser.exe=d;mscoree,mshtml='
setsid $SHOP/tools/sandbox --display 119 $W -- bash $W/scripts/session.sh >$W/session.log 2>&1 & echo $! >$W/sandbox.pid
sleep 1; cat $W/*.pid; cat $W/session.log
