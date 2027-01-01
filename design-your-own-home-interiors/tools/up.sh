# up.sh D1 D2 : start MAME without a window, in emulated time (as fast as it goes), waiting for steps
W=~/work/dyoh-int; export W; mkdir -p $W/take $W/cfg/sta
S=${WORKSHOP:?workshop folder}/tools/sandbox
bash $W/scripts/down.sh
echo "#seq 0" > $W/cfg/steps.txt; echo none > $W/cfg/done.txt
setsid nice -n 5 $S $W -- env W=$W SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy mame apple2gs -rompath "$W/roms2;$W/roms" \
 -cfg_directory $W/cfg2 -nvram_directory $W/cfg/nvram -homepath $W/cfg -inipath $W/cfg -state_directory $W/cfg/sta -diff_directory $W/cfg/diff \
 -snapshot_directory $W/shots -snapview native -ramsize 4M -video none -sound none -skip_gameinfo -nothrottle -seconds_to_run 100000 \
 -autoboot_script $W/scripts/auto.lua -autoboot_delay 0 -flop3 "$1" -flop4 "$2" >$W/cfg/mame.log 2>&1 &
echo $! > $W/cfg/auto.pid; sleep 3
