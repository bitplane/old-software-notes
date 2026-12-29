#!/bin/bash
# run in the box: start Windows 3.1 with RoadEng in DOSBox-X on :131, in the sandbox (no network)
# W = work folder with C/ (a Windows 3.1 disk with C:\ROADENG); SHOP = the workshop folder (found from this script)
W=${W:-$HOME/work/roadeng-early}; 
SHOP=${SHOP:-$(cd "$(dirname "$(readlink -f "$0")")/../../../../.." && pwd)}
[ -x "$SHOP/tools/sandbox" ] || { echo "set SHOP to the workshop folder" >&2; exit 1; }   # needed if this script is copied elsewhere
mkdir -p $W/out $W/scripts $W/shots
sed "s|@W@|$W|;s|SURVEY.EXE|${EXE:-SURVEY.EXE}|" "$(dirname "$0")/dosbox.conf.in" > $W/scripts/dosbox.conf
setsid $SHOP/tools/sandbox --display 131 $W -- env SDL_VIDEODRIVER=x11 SDL_AUDIODRIVER=dummy dosbox-x -conf $W/scripts/dosbox.conf -nomenu >$W/out/dosbox.log 2>&1 &
echo "dosbox-sandbox $!" >>$W/out/pids
