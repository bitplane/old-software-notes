# run.sh CMD...   : run wine command in sandbox, in background
W=$HOME/tmp/oc-learn-watt
export WINEPREFIX=$W/pfx WINEDEBUG=-all
setsid "${SHOP:?set SHOP to the workshop folder}"/tools/sandbox --display 181 $W -- "$@" >>$W/wine.log 2>&1 &
echo $! > $W/sandbox.pid
