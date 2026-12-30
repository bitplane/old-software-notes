#!/bin/bash
W=${WORK:?set WORK to the work folder}
bash $W/scripts/stop.sh
for i in $(seq 1 20); do ps -eo args | grep -v grep | grep -q "tools/sandbox --display 320 $W" || break; sleep 1; done
bash $W/scripts/start.sh ${1:-25}
