cd $HOME/work/minicad; export WINEPREFIX=$PWD/prefix WINEDEBUG=-all
if [ "$1" = reg ]; then
  kill $(cat sandbox.pid) 2>/dev/null; sleep 6

  SHOP=$(cat steps/shop); $SHOP/tools/sandbox --display 175 $PWD -- bash -c 'wine reg add "HKCU\\Software\\Wine\\X11 Driver" /v GrabPointer /d N /f; wineserver -w' >reg.log 2>&1
  tail -3 reg.log
fi
bash restart.sh >/dev/null 2>&1
. ./lib3.sh
k ctrl+i; sleep 1; w=$(xdotool search --onlyvisible --name "^Obj Info" | head -1); xdotool windowmove $w 870 450; sleep 1
full r14
