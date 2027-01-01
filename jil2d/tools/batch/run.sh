# run.sh DRIVE : boot, run DRIVE/M.JIL, wait for DONE.FIG
. ~/work/jil2d/scripts/lib.sh
D=${1:-drive}
start $D; sleep 8; warp off; sleep .5; click 450 327; sleep 2
typ '.read-macro M.JIL'; warp on
for i in $(seq 1 ${2:-150}); do [ -f $W/$D/DONE.FIG ] && break; sleep .5; done
sleep 1; warp off; shot end_$D; stop
[ -f $W/$D/DONE.FIG ] && echo DONE || echo NOTDONE
