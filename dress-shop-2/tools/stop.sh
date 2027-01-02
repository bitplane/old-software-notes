# stops only the DOSBox-X and Xvfb of this job, by the saved process ids (run in the box)
J=${JOB:-oc-try-dress-shop-2}; W=$HOME/tmp/$J; SHOP=${SHOP:?workshop folder}
$SHOP/tools/pause -r $J >/dev/null 2>&1
kill $(cat $W/dosbox.pid) 2>/dev/null; sleep 2
[ "$1" = all ] && kill $(cat $W/xvfb.pid) 2>/dev/null
true
