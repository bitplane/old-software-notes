#!/bin/bash
# play.sh TAKE.txt OUTDIR DISK (all inside the work folder $W; WS is the workshop; REC=1 to record): one take in MAME, no window, no network. In the box.
W=${W:?the work folder}; WS=${WS:?the workshop folder}; O=$W/$2; mkdir -p $O/snap
exec timeout ${T:-500} $WS/tools/sandbox $W -- env OUT=$O TAKE=$W/$1 VOICE=$W/voice/len.txt REC=${REC:-0} SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy \
 mame ti99_4a -rompath $W/emu/roms -cart $W/emu/editass.rpk -ioport peb -ioport:peb:slot2 32kmem -ioport:peb:slot8 tifdc -flop1 $W/$3 \
 -video none -sound none -nothrottle -skip_gameinfo -autoboot_delay 0 -autoboot_script $W/scripts/film.lua -snapshot_directory $O/snap \
 -cfg_directory $O/cfg -nvram_directory $O/nvram -state_directory $O/sta -diff_directory $O/diff -homepath $O/home >$O/mame.log 2>&1 </dev/null
