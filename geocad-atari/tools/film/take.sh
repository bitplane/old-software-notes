#!/bin/bash
# tools/box bash take.sh [--rec] : boot fresh and perform (log in take.log)
: "${WORK:?set WORK to the scratch folder}" "${SHOP:?set SHOP to the workshop folder}"; export WORK SHOP; cd $WORK
bash scripts/stop.sh >/dev/null 2>&1; sleep 1
rm -f st/GEOCAD/KARTEN/NORD.MAP cues.tsv
bash scripts/start.sh >/dev/null 2>&1
cd scripts; timeout 1500 python3 -u perform.py "$@" >$WORK/take.log 2>&1; echo "DONE $?" >>$WORK/take.log
