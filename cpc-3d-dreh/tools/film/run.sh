#!/bin/bash
# tools/box env WORKSHOP=... bash W/tools/run.sh TAKE STEPS : run MAME headless on a step list; screens go to TAKE/
set -e
W=$(cd "$(dirname "$0")/.." && pwd); T=$W/$1; mkdir -p $T/snap   # the work folder is the one above tools/
cp $2 $T/steps.txt; cp $W/${3:-master.dsk} $T/prog.dsk; cp $W/master.dsk $T/fresh.dsk; cp $W/blank.dsk $T/data.dsk
rm -f $T/rec.fifo; mkfifo $T/rec.fifo
python3 -I $W/tools/rec.py $T & R=$!
${WORKSHOP:?}/tools/sandbox $W -- env W=$T LISTKEYS=$LISTKEYS SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy timeout ${LIMIT:-500} \
  /usr/games/mame cpc6128 -rompath $W/roms -flop1 $T/prog.dsk -video none -sound none -nothrottle -skip_gameinfo \
  -snapshot_directory $T/snap -cfg_directory $T/cfg -nvram_directory $T/nv -autoboot_script $W/tools/drive.lua -autoboot_delay 0 > $T/mame.log 2>&1 || echo "mame rc $?"
wait $R || true
tail -3 $T/mame.log; ls $T/f | wc -l
