# up.sh [EXTRA MAME OPTIONS] : start MAME with the step engine, stopped by SIGSTOP between batches
W=~/work/animasia-3d; export W; S=~/oldcad-data/tools/sandbox
[ -f $W/cfg/mame.pid ] && bash $W/scripts/dn.sh
for f in q.txt done.txt ack.txt; do rm -f $W/cfg/$f; done
if [ ! -S /tmp/.X11-unix/X394 ]; then setsid Xvfb :394 -screen 0 1024x768x24 -nolisten tcp >$W/cfg/xvfb.log 2>&1 & echo $! > $W/cfg/xvfb.pid; sleep 1; fi
setsid $S --display 394 $W -- env W=$W SDL_AUDIODRIVER=dummy mame apple2gs -rompath "$W/roms2;$W/roms" -cfg_directory $W/cfg -nvram_directory $W/cfg/nvram -snapshot_directory $W/shots -diff_directory $W/cfg/diff -state_directory $W/cfg/sta -homepath $W/cfg -inipath $W/cfg -ramsize 4M -video none -seconds_to_run 100000 -sound none -skip_gameinfo -autoboot_script $W/scripts/eng.lua -autoboot_delay 0 -nothrottle -flop1 $W/run/data5.po -flop3 $W/run/sys.po -flop4 $W/run/anim.2mg "$@" >$W/cfg/mame.log 2>&1 </dev/null &
p=$!; m=
for i in 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15; do sleep 1
 for c in $(ps -o pid= --ppid $p); do for q in $c $(ps -o pid= --ppid $c); do for z in $q $(ps -o pid= --ppid $q); do [ "$(cat /proc/$z/comm 2>/dev/null)" = mame ] && m=$z; done; done; done
 [ -n "$m" ] && break; done
echo $m > $W/cfg/mame.pid; echo mame $m
