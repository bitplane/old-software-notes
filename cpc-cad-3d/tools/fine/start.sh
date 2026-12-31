# box: bash start.sh FLOP1 [FLOP2]  (leaves MAME running; stop with m.sh 'manager.machine:exit()')
W=~/work/JOB; cd $W/mame
if [ ! -S /tmp/.X11-unix/X446 ]; then setsid Xvfb :446 -screen 0 1024x768x24 -nolisten tcp >$W/xvfb.log 2>&1 </dev/null & echo $! >$W/xvfb.pid; sleep 1; fi
export DISPLAY=:446
rm -f out.txt cmd.lua
f2=(); [ -n "$2" ] && f2=(-flop2 "$2")
setsid ${SHOP:?set to the workshop folder}/tools/sandbox --display 446 "$W" -- /usr/games/mame cpc6128 -rompath $W/mame/roms -flop1 "$1" "${f2[@]}" \
  -video none -sound none -skip_gameinfo -nothrottle -snapshot_directory $W/mame/snap -cfg_directory $W/mame/cfg -nvram_directory $W/mame/nvram \
  -autoboot_delay 1 -autoboot_script $W/mame/drive.lua >$W/mame/mame.log 2>&1 </dev/null &
echo $! >$W/mame/mame.pid
