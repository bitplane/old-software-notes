#!/bin/bash
# tools/box timeout 900 bash run.sh TAKE STEPS [TAPE] : run MAME headless on a step list; screens go to TAKE/
set -e
W=$(cd "$(dirname "$0")/.." && pwd); T=$W/$1; mkdir -p $T/snap   # the work folder is the one above tools/
cp $2 $T/steps.txt; cp $W/${3:-vol.cdt} $T/tape.cdt
rm -f $T/rec.fifo; mkfifo $T/rec.fifo
python3 -I $W/tools/rec.py $T & R=$!
${WORKSHOP:?}/tools/sandbox $W -- env W=$T SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy timeout ${LIMIT:-800} \
  /usr/games/mame cpc464 -rompath $W/roms -cass $T/tape.cdt -video none -sound none -nothrottle -skip_gameinfo \
  -snapshot_directory $T/snap -cfg_directory $T/cfg -nvram_directory $T/nv -autoboot_script $W/tools/drive.lua -autoboot_delay 0 > $T/mame.log 2>&1 || echo "mame rc $?"
wait $R || true
tail -3 $T/mame.log; ls $T/f | wc -l
