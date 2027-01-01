# settings shared by the scripts: override D and W from the outside
W=${W:-~/work/metasequoia-le}
D=${D:-257}
S=${SHOP:?set SHOP to the workshop folder}/tools/sandbox
export DISPLAY=:$D
tree() { local c; for c in $(pgrep -P "$1"); do tree "$c"; done; echo "$1"; }
pause() { [ -f $W/sandbox.pid ] && kill -STOP $(tree $(cat $W/sandbox.pid)) 2>/dev/null; true; }
cont()  { [ -f $W/sandbox.pid ] && kill -CONT $(tree $(cat $W/sandbox.pid)) 2>/dev/null; true; }
