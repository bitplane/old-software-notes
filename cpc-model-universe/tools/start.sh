# start Model Universe (keyboard control), at the MAIN MENU:  tools/box timeout 120 bash start.sh  (a.dsk = copy of side A, b.dsk = data)
W=$HOME/tmp/oc-${JOB:-try-cpc-model-universe}; cd $W
bash $W/kit/cpc-start.sh ${JOB:-try-cpc-model-universe} ${DISP:-166} a.dsk b.dsk ${EXTRA:-}
D=${DISP:-166}; . $W/kit/cpc-drive.sh; cpc_focus
line 'run"disc' 12; tap y; sleep 6; tap 1; sleep 45; tap k; sleep 4
