# in the box: bash run.sh TAKE STEPSFILE PROGDISK PICDISK : MAME headless on a step list; screens go to TAKE/
set -e
W=$(cd "$(dirname "$0")/.." && pwd); T=$W/$1; mkdir -p $T/snap $T/f
cp $W/$2 $T/steps.txt; cp "$W/$3" $T/prog.do; cp "$W/$4" $T/pics.do
if ! [ -S /tmp/.X11-unix/X390 ]; then setsid Xvfb :390 -screen 0 1024x768x24 -nolisten tcp >$W/xvfb.log 2>&1 </dev/null & echo $! > $W/xvfb.pid; sleep 1.5; fi
mkdir -p $T/cfg; cp $W/tools/mono.cfg $T/cfg/apple2ee.cfg
rm -f $T/rec.fifo; mkfifo $T/rec.fifo
python3 -I $W/tools/rec.py $T & R=$!
${SHOP:?the workshop folder}/tools/sandbox --display 390 $W -- env W=$T SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy timeout ${LIMIT:-240} \
  /usr/games/mame apple2ee -gameio paddles -rompath $W/roms -flop1 $T/prog.do -flop2 $T/pics.do -sl4 "" -video none -sound none -nothrottle -skip_gameinfo \
  -snapshot_directory $T/snap -cfg_directory $T/cfg -nvram_directory $T/nv -autoboot_script $W/tools/drive.lua -autoboot_delay 0 > $T/mame.log 2>&1 || echo "mame rc $?"
timeout 30 tail --pid=$R -f /dev/null || kill $R
tail -3 $T/mame.log; ls $T/f | wc -l; ls $T/snap | wc -l
