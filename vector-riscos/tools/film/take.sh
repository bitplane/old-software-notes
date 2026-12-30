#!/bin/bash
# take.sh - in the box: boot RISC OS afresh, then take.py (records about 4 minutes)
T=$(cd "$(dirname "$0")" && pwd); export W=${W:-${T%/*}}
bash $T/stop.sh; bash $T/start.sh; sleep 30; timeout 90 bash $T/setup.sh || exit 1; echo "400 300" >$W/pos.txt
cd $T && timeout 500 python3 take.py
