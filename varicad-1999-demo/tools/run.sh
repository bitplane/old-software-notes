# start one wine program in the sandbox: run.sh LOG EXE [ARGS]
. "$(dirname "$0")/env.sh"
L=$1; shift
cd $SHOP
setsid tools/sandbox --display $D $J -- bash -c 'cd "$(dirname "$1")" && wine "$@"; wineserver -w' _ "$@" >$J/$L.log 2>&1 &
echo $! > $J/$L.pid
