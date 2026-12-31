# usage: start.sh FLOP3 [FLOP4] ; extra MAME options in $MOPT
W=${W:-$HOME/work/animasia-3d}
export W
S=${SANDBOX:?set SANDBOX to the path of tools/sandbox}
if [ ! -S /tmp/.X11-unix/X280 ]; then
  setsid Xvfb :280 -screen 0 1024x768x24 -nolisten tcp >$W/cfg/xvfb.log 2>&1 &
  echo $! > $W/cfg/xvfb.pid
  sleep 1
fi
rm -f $W/cfg/cmd.txt $W/cfg/ack.txt
media=(); [ -n "$SL4" ] && media+=(-sl4 ""); [ -n "$1" ] && media+=(-flop3 "$1"); [ -n "$2" ] && media+=(-flop4 "$2")
setsid $S --display 280 $W -- env W=$W SDL_AUDIODRIVER=dummy mame ${MACH:-apple2gs} -rompath "$W/roms2;$W/roms" \
  -cfg_directory $W/cfg -nvram_directory $W/cfg/nvram -snapshot_directory $W/shots -diff_directory $W/cfg/diff -state_directory $W/cfg/sta \
  -homepath $W/cfg -inipath $W/cfg ${RAM--ramsize 4M} -window -nomaximize -video soft -sound none -skip_gameinfo -mouse \
  -autoboot_script $W/scripts/ctl.lua -autoboot_delay 0 $MOPT "${media[@]}" >$W/cfg/mame.log 2>&1 &
echo $! > $W/cfg/mame.pid
