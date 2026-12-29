W=$HOME/work/cpc-volumes; cd $W/mame
setsid ~/oldcad-data/tools/sandbox --display 152 "$W" -- /usr/games/mame cpc464 -rompath $W/mame/roms -cass ${TAPE:-$W/vol.cdt} \
  -video none -sound none -skip_gameinfo -nothrottle -snapshot_directory $W/mame/snap -cfg_directory $W/mame/cfg -nvram_directory $W/mame/nvram \
  -autoboot_delay 1 -autoboot_script $W/mame/drive.lua >$W/mame/mame.log 2>&1 </dev/null &
echo $! > $W/mame/mame.pid
# m.sh LUA : run one snippet inside MAME and print the answer
