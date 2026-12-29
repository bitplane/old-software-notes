#!/bin/bash
# start.sh [DISK1 [DISK2]] : start MAME (TI-99/4A, E/A cartridge, 32K memory, TI disk controller) with no
# window and no network, then pause it.  Run inside the box.
W=${W:-$HOME/work/cad-master-ti99}; E=$W/emu; R=$E/run   # work folder; scripts in $W/scripts, ROMs in $E/roms
SHOP=${SHOP:-~/oldcad-data}
mkdir -p $R/snap
if [ -f $R/pid ] && [ "$(cat /proc/$(cat $R/pid)/comm 2>/dev/null)" = mame ]; then kill -KILL $(cat $R/pid); sleep 1; fi
rm -f $R/cmd $R/done $R/pid
d1=${1:-$E/disk1.dsk}; d2=${2:-$E/disk2.dsk}
f=(); [ -f "$d1" ] && f+=(-flop1 "$d1"); [ -f "$d2" ] && f+=(-flop2 "$d2")
setsid $SHOP/tools/sandbox $W -- env TI_DIR=$R SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy mame ti99_4a \
  -rompath $E/roms -cart $E/editass.rpk -ioport peb -ioport:peb:slot2 32kmem -ioport:peb:slot8 tifdc "${f[@]}" \
  -video none -sound none -nothrottle -skip_gameinfo -autoboot_delay 0 -autoboot_script $W/scripts/drive.lua \
  -snapshot_directory $R/snap -cfg_directory $R/cfg -nvram_directory $R/nvram -state_directory $R/sta -diff_directory $R/diff \
  -homepath $R/home >$R/mame.log 2>&1 </dev/null &
sp=$!
for i in $(seq 40); do
  sleep 0.3
  p=$sp; for j in 1 2 3 4 5; do c=$(ps -o pid= --ppid $p | head -1 | tr -d ' '); [ -z "$c" ] && break; p=$c; [ "$(cat /proc/$p/comm)" = mame ] && break; done
  [ "$(cat /proc/$p/comm 2>/dev/null)" = mame ] && break
done
[ "$(cat /proc/$p/comm 2>/dev/null)" = mame ] || { echo "no mame"; tail -20 $R/mame.log; exit 1; }
echo $p > $R/pid; sleep 1.5; kill -STOP $p; echo "mame $p started, paused"; grep -iv '^$' $R/mame.log | head -8
