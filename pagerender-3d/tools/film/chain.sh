#!/bin/bash
# chain.sh WORK DISPLAY : from the workshop folder. WORK is the job folder, with WORK/amiga holding these scripts,
# the program's disk 1 in amiga/sys (s/Startup-Sequence: stack 20000, cd SYS:, Page3D) and amiga/results.
A=$1/amiga; D=${2:?display}
up() { tools/box timeout 60 env LABEL=Page3D bash $A/start.sh $D >/dev/null; }
up || exit 1
for p in a b c d e; do tools/box timeout 900 python3 -I $A/take.py $D $p || exit 1; done
tools/box timeout 30 bash $A/stop.sh; sleep 2
up || exit 1
tools/box timeout 400 python3 -I $A/take.py $D f
tools/box timeout 30 bash $A/stop.sh
