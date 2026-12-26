#!/bin/bash
# boot.sh [seconds] - on the machine with the emulator: runs an Atari ST with C: = the folder c/ on hidden display :511, until ./stop is made or the time is up.
# MON=mono|rgb sets the screen, AUTO a program to start, e.g. 'C:\CAD3D\CAD3D.PRG', EXTRA more options
cd $HOME/tmp/st-cad-kidron-learn; . ./hidden-display.sh; export DISPLAY=:511 LD_LIBRARY_PATH=$PWD/root/usr/lib/x86_64-linux-gnu HOME=$PWD/home; rm -f stop; mkdir -p shots home
xdpyinfo -display :511 >/dev/null 2>&1 && { echo "display :511 is already in use"; exit 1; }
rm -f fifo
Xvfb :511 -screen 0 1400x1000x24 & X=$!; hidden_ready 511 || { kill $X; exit 1; }
A=(); [ -n "$AUTO" ] && A=(--auto "$AUTO")
nice root/usr/bin/hatari --confirm-quit off --tos emutos/${ROM:-emutos-512k-1.4/etos512us.img} --machine ${M:-ste} --memsize ${MEM:-1} --cpuclock ${MHZ:-8} --cpulevel ${CPU:-0} --monitor ${MON:-mono} --sound off --mousewarp off --statusbar off --drive-led off --window --zoom ${Z:-1} --borders off --frameskips 0 \
  --fast-forward off --fastfdc on --cmd-fifo $PWD/fifo --harddrive $PWD/c "${A[@]}" $EXTRA > hatari.log 2>&1 & U=$!
echo "$X $U" > pids; t=0
while kill -0 $U 2>/dev/null && [ ! -e stop ] && [ $t -lt ${1:-3600} ]; do
  [ $t -lt 8 ] && w=$(xdotool search --onlyvisible --pid $U 2>/dev/null | head -1) && [ -n "$w" ] && { xdotool windowmove $w 0 0; xdotool windowfocus $w; }; sleep 1; t=$((t+1)); done
kill -CONT $U; kill $U; sleep 1; kill -9 $U 2>/dev/null; kill $X; echo > pids
