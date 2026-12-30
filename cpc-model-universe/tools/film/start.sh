# goes in the work folder as mame/start.sh, with drive.lua, lib.lua and m.sh; SHOP is the workshop folder
W=~/work/cpc-model-universe; cd $W/mame
[ -f mame.pid ] && kill $(cat mame.pid) 2>/dev/null; sleep 1; rm -f cmd.lua out.txt
cp $W/${DATA:-b.d88} $W/work.d88; cp $W/a.dsk $W/worka.dsk
setsid ${SHOP:?}/tools/sandbox --display 337 "$W" -- /usr/games/mame cpc6128 -rompath $W/mame/roms -flop1 $W/worka.dsk -flop2 $W/work.d88 ${EXTRA:--upd765:1 3ssdd} \
  -video none -sound none -skip_gameinfo -nothrottle -snapshot_directory $W/mame/snap -cfg_directory $W/mame/cfg -nvram_directory $W/mame/nvram \
  -autoboot_delay 1 -autoboot_script $W/mame/drive.lua >$W/mame/mame.log 2>&1 </dev/null &
echo $! > mame.pid
