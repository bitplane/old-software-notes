#!/bin/bash
# make.sh WORKSHOP WORK: records the three sessions and cuts the film. Not inside the box; it calls the box itself.
# WORK holds scripts/ (these files), emu/ and voice/ (ID.wav and len.txt, spoken from lines.txt with shared/voice/speak).
# r1, r1b and r2 must not exist yet: an old cfg/ folder in one of them changes how the keys are read.
set -e
WS=$(cd "$1" && pwd); W=$(cd "$2" && pwd); B=$WS/tools/box
run() { timeout 1250 $B env W=$W WS=$WS REC=$1 T=1200 bash $W/scripts/play.sh scripts/$2 $3 emu/film.dsk; }
cp $W/emu/orig.dsk $W/emu/film.dsk
run p02,p02c,p06,p09 take1b.txt r1
cp $W/emu/orig.dsk $W/emu/film.dsk
run p12,p14 take1b.txt r1b
cp $W/emu/film.dsk $W/emu/film-saved.dsk
run 1 take2.txt r2
timeout 1800 python3 $W/scripts/cut.py $W $W/cad-master-ti99.mp4
