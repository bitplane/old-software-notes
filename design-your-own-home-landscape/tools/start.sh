# usage: start.sh [FLOP4] ; boots GS/OS (run/boot.2mg) with the second drive, opens the program. Leaves MAME paused.
W=~/work/dyoh-land; export W
S=${SHOP:?set SHOP to the workshop folder}/tools/sandbox
bash $W/scripts/stop.sh
if [ ! -S /tmp/.X11-unix/X256 ]; then
  setsid Xvfb :256 -screen 0 1024x768x24 -nolisten tcp >$W/cfg/xvfb.log 2>&1 &
  echo $! > $W/cfg/xvfb.pid
  sleep 1
fi
rm -f $W/cfg/cmd.txt $W/cfg/ack.txt $W/cfg/mouse.txt
F4=${1:-$W/run/land.2mg}
setsid $S --display 256 $W -- env W=$W SDL_AUDIODRIVER=dummy mame apple2gs -rompath "$W/roms2;$W/roms" \
  -cfg_directory $W/cfg -nvram_directory $W/cfg/nvram -snapshot_directory $W/shots -diff_directory $W/cfg/diff -state_directory $W/cfg/sta \
  -homepath $W/cfg -inipath $W/cfg -ramsize 4M -window -nomaximize -video soft -sound none -skip_gameinfo -mouse \
  -autoboot_script $W/scripts/ctl.lua -autoboot_delay 0 -nothrottle -flop3 $W/run/boot.2mg -flop4 "$F4" $MOPT >$W/cfg/mame.log 2>&1 </dev/null &
echo $! > $W/cfg/sandbox.pid
sleep 2
p=$(cat $W/cfg/sandbox.pid); m=
for i in 1 2 3 4 5; do
  for c in $(ps -o pid= --ppid $p); do
    [ "$(cat /proc/$c/comm)" = mame ] && m=$c
    for g in $(ps -o pid= --ppid $c); do [ "$(cat /proc/$g/comm)" = mame ] && m=$g
      for h in $(ps -o pid= --ppid $g); do [ "$(cat /proc/$h/comm)" = mame ] && m=$h; done; done
  done
  [ -n "$m" ] && break; sleep 1
done
echo $m > $W/cfg/mame.pid; echo mame pid $m
sleep ${BOOT:-22}
python3 -I $W/scripts/drive.py slow
kill -STOP $m
