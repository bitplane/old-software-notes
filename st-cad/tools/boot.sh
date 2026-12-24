#!/bin/bash
# boot.sh [seconds] - on EMU_HOST: runs an Atari with C: = the folder c/ on hidden display :211, until ./stop is made or the time is up.
# W, H, P set the screen (1024x768, 4 planes); M the machine; AUTO a program to start, e.g. 'C:\ST-CAD\ST-CAD.APP'
cd $HOME/tmp/st-cad-learn; . ./hidden-display.sh; export DISPLAY=:211 LD_LIBRARY_PATH=$PWD/root/usr/lib/x86_64-linux-gnu HOME=$PWD/home; rm -f stop; mkdir -p shots home
xdpyinfo -display :211 >/dev/null 2>&1 && { echo "display :211 is already in use"; exit 1; }
Xvfb :211 -screen 0 1400x1000x24 & X=$!; hidden_ready 211 || { kill $X; exit 1; }
A=(); [ -n "$AUTO" ] && A=(--auto "$AUTO")
LD_PRELOAD=$PWD/root/usr/lib/x86_64-linux-gnu/faketime/libfaketime.so.1 FAKETIME=-9496d nice root/usr/bin/hatari --confirm-quit off --tos emutos/emutos-512k-1.4/${ROM:-etos512us.img} --machine ${M:-tt} --memsize ${MEM:-8} --ttram ${TT:-0} --addr24 ${A24:-off} --cpuclock ${MHZ:-32} --vdi on --vdi-planes ${P:-4} --vdi-width ${W:-1024} --vdi-height ${H:-768} --sound off --mousewarp off --statusbar off --drive-led off --window --zoom 1 \
  --fast-forward off --fastfdc on --cmd-fifo $PWD/fifo --harddrive $PWD/c "${A[@]}" $EXTRA > hatari.log 2>&1 & U=$!
echo "$X $U" > pids; t=0
while kill -0 $U 2>/dev/null && [ ! -e stop ] && [ $t -lt ${1:-3600} ]; do
  [ $t -lt 8 ] && w=$(xdotool search --onlyvisible --pid $U 2>/dev/null | head -1) && [ -n "$w" ] && { xdotool windowmove $w 0 0; xdotool windowfocus $w; }; sleep 1; t=$((t+1)); done
kill -CONT $U; kill $U; sleep 1; kill -9 $U 2>/dev/null; kill $X; echo > pids
