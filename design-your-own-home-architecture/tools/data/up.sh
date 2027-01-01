# up.sh : start MAME with the step engine (emulated time), stopped by SIGSTOP between batches
W=~/work/dyoh-arch; export W; S=$WORKSHOP/tools/sandbox
[ -f $W/cfg/mame.pid ] && bash $W/mine/dn.sh
rm -f $W/cfg/q.txt $W/cfg/done.txt $W/cfg/ack.txt
if [ ! -S /tmp/.X11-unix/X500 ]; then setsid Xvfb :500 -screen 0 1024x768x24 -nolisten tcp >$W/cfg/xvfb.log 2>&1 </dev/null & echo $! > $W/cfg/xvfb.pid; sleep 1; fi
setsid $S --display 500 $W -- env W=$W SDL_AUDIODRIVER=dummy mame apple2gs -rompath "$W/roms2;$W/roms" -cfg_directory $W/cfg -nvram_directory $W/cfg/nvram -snapshot_directory $W/shots -diff_directory $W/cfg/diff -state_directory $W/cfg/sta -homepath $W/cfg -inipath $W/cfg -ramsize 4M -video none -noautoframeskip -frameskip 0 -seconds_to_run 100000 -sound none -skip_gameinfo -autoboot_script $W/mine/eng.lua -autoboot_delay 0 -nothrottle -flop3 $W/run/boot.2mg -flop4 $W/run/arch.2mg >$W/cfg/mame.log 2>&1 </dev/null &
p=$!; m=
for i in 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15; do sleep 1
 for c in $(ps -o pid= --ppid $p); do for q in $c $(ps -o pid= --ppid $c); do for z in $q $(ps -o pid= --ppid $q); do [ "$(cat /proc/$z/comm 2>/dev/null)" = mame ] && m=$z; done; done; done
 [ -n "$m" ] && break; done
echo $m > $W/cfg/mame.pid; echo mame $m
