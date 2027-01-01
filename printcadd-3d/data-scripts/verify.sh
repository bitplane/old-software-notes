cd ~/work/printcadd-3d; setsid bash scripts/r.sh scripts/verify.py >verify.out 2>&1 </dev/null & echo $! > verify.pid; cat verify.pid
