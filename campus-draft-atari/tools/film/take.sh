#!/bin/bash
# take.sh main|output [perform options] - run inside tools/box: fresh emulator, the take, recording kept as takes/PART.avi
set -e
W=$(cd "$(dirname "$0")/.." && pwd); part=$1; shift
cd "$W"
tools/session.sh stop
if [ "$part" = main ]; then
    mkdir -p c && rm -f c/HEADGATE.DRA c/HEADGATE.PLT && cp disks/draft.prg disks/draft.rsc c/
    tools/session.sh start c DRAFT.PRG
else
    mkdir -p c2 && cp disks/output.prg disks/output.rsc disks/screen.sys takes/HEADGATE.PLT c2/
    tools/session.sh start c2 OUTPUT.PRG
fi
sleep 45
rm -f takes/take.avi recording
LIMIT=2700 timeout 2800 python3 -B tools/perform.py "$part" "$@"
LIMIT=300 timeout 320 python3 -B tools/camp.py stoprec
mv takes/take.avi takes/$part.avi
[ "$part" = main ] && cp c/HEADGATE.DRA c/HEADGATE.PLT takes/
tools/session.sh stop
