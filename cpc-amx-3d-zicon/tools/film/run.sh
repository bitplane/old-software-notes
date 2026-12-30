#!/bin/bash
# tools/box bash run.sh TAKE STEPS : run MAME headless on a step list. NOREC=1 = no pictures. DATA= disk for drive B
W=~/work/cpc-amx-3d-zicon; T=$W/$1; mkdir -p $T/snap
cp $2 $T/steps.txt; python3 -I $W/tools/d88.py to $W/${DATA:-prog.dsk} $T/prog.d88
if [ -z "$NOREC" ]; then rm -f $T/rec.fifo; mkfifo $T/rec.fifo; python3 -I $W/tools/rec.py $T & R=$!; fi
~/oldcad-data/tools/sandbox $W -- env W=$T NOREC=$NOREC RECFROM=$RECFROM CT=$CT BR="$BR" BL="$BL" BU="$BU" BD="$BD" BX="$BX" BZ="$BZ" BM="$BM" PXA=$PXA PYA=$PYA TAP=$TAP GAP=$GAP SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy timeout ${LIMIT:-500} \
  /usr/games/mame cpc6128 -rompath $W/roms -flop1 $T/prog.d88 -video none -sound none -wavwrite $T/a.wav -nothrottle -skip_gameinfo \
  -snapshot_directory $T/snap -cfg_directory $T/cfg -nvram_directory $T/nv -autoboot_script $W/tools/drive.lua -autoboot_delay 0 > $T/mame.log 2>&1 || echo "mame rc $?"
[ -n "$R" ] && wait $R
tail -3 $T/mame.log; tail -4 $T/events.log
python3 -I $W/tools/d88.py from $T/prog.d88 $T/data-out.dsk
