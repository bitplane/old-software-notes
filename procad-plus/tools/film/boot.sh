#!/bin/bash
# boot.sh - in the box: stop my emulator, boot afresh, start ProCAD+. SHOP = the workshop folder.
T=$(cd "$(dirname "$0")" && pwd); export W=${W:-${T%/*}} DN=370
bash $T/stop.sh; bash $T/start.sh; sleep 30; timeout 150 bash $T/setup.sh; echo "480 270" >$W/pos.txt
