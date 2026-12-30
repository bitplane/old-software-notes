#!/bin/bash
# tools/box bash reopen.sh TAKE : start the machine again with the disk the take left, Rec the picture, snapshot it
W=${W0:?set W0 to the work folder}; T=$W/reopen; mkdir -p $T/snap
cp $W/boot.dsk $T/a.dsk; cp $W/$1/b.mfi $T/b.mfi; rm -f $T/rec.fifo $T/more.txt; rm -rf $T/f; mkfifo $T/rec.fifo
printf '%s\n' 'W 4' 'T |cpm' 'W 1' 'K Return' 'W 14' 'T b:' 'W 1' 'K Return' 'W 4' 'T a:draw' 'W 1' 'K Return' 'W 40' 'Q 8' > $T/steps.txt
python3 -I - $W/tools >> $T/steps.txt <<'P'
import sys, os; sys.path.insert(0, sys.argv[1])
from go import moves
print('\n'.join(moves(387,132,188,42) + ['K Space','Q 12','W 8','T rota','W 1','K Return','Q 30','W 90','S reopen','M done']))
P
python3 -I $W/tools/rec.py $T & R=$!
${WORKSHOP:?set WORKSHOP to the workshop folder}/tools/sandbox $W -- env W=$T SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy timeout 600 \
  /usr/games/mame cpc6128 -rompath $W/roms -flop1 $T/a.dsk -flop2 $T/b.mfi -video none -sound none -nothrottle -skip_gameinfo \
  -snapshot_directory $T/snap -cfg_directory $T/cfg -nvram_directory $T/nv -autoboot_script $W/tools/drive.lua -autoboot_delay 0 > $T/mame.log 2>&1
wait $R
floptool flopconvert mfi hfe $W/$1/b.mfi $T/b.hfe >/dev/null && python3 -I $W/tools/unhfe.py $T/b.hfe $W/draw.dsk $T/saved.dsk && python3 -I $W/tools/cpcdsk.py $T/saved.dsk get $T/files && ls -la $T/files | grep -i rota
