#!/bin/bash
# tools/box bash run.sh TAKE : MAME headless, steps from TAKE/steps.txt then TAKE/more.txt
W=${W0:?set W0 to the work folder}; T=$W/$1; mkdir -p $T/snap
cp $W/boot.dsk $T/a.dsk; floptool flopconvert dsk mfi $W/draw.dsk $T/b.mfi >/dev/null
rm -f $T/rec.fifo $T/more.txt; rm -rf $T/f; mkfifo $T/rec.fifo
python3 -I $W/tools/rec.py $T & R=$!
${WORKSHOP:?set WORKSHOP to the workshop folder}/tools/sandbox $W -- env W=$T LISTKEYS=1 SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy timeout ${LIMIT:-600} \
  /usr/games/mame cpc6128 -rompath $W/roms -flop1 $T/a.dsk -flop2 $T/b.mfi -video none -sound none -nothrottle -skip_gameinfo \
  -snapshot_directory $T/snap -cfg_directory $T/cfg -nvram_directory $T/nv -autoboot_script $W/tools/drive.lua -autoboot_delay 0 > $T/mame.log 2>&1 || echo "mame rc $?"
wait $R || true
tail -3 $T/mame.log
