#!/bin/bash
# start.sh - (re)start Hatari with the program on display :208, C: = work/st/d. Run in the box.
W=~/work/student-cad2-data; cd $W
if [ -s emu.pid ] && kill -0 $(cat emu.pid) 2>/dev/null; then kill -- -$(cat emu.pid) 2>/dev/null || kill $(cat emu.pid); sleep 2; fi
if ! xdpyinfo -display :208 >/dev/null 2>&1; then setsid Xvfb :208 -screen 0 1400x1000x24 -nolisten tcp </dev/null >xvfb.log 2>&1 & echo $! > xvfb.pid; sleep 1.5; fi
setsid timeout -k 5 ${SECS:-3600} ~/oldcad-data/tools/sandbox --display 208 $W -- env SDL_VIDEODRIVER=x11 SDL_AUDIODRIVER=dummy hatari --confirm-quit off --tos $W/dl/emutos/x/emutos-1024k-1.3/etos1024k.img --machine ste ${COUNTRY:+--country $COUNTRY} --memsize 4 --cpuclock 16 --monitor ${MON:-mono} --sound off --mousewarp off --statusbar off --drive-led off --window --zoom 1 --borders off --fast-forward off --fastfdc on --harddrive $W/work/st/d ${KEYMAP:+--keymap $KEYMAP} ${PRN:+--printer $PRN} --auto 'C:\CAD2.PRG' </dev/null >emu.log 2>&1 &
echo $! > emu.pid
for i in $(seq 9); do sleep 1; if [ $i = 3 ]; then w=$(DISPLAY=:208 xdotool search --onlyvisible --name . 2>/dev/null | tail -1); DISPLAY=:208 xdotool windowmove $w 0 0 windowfocus $w; fi; done
kill -0 $(cat emu.pid) || { echo died; tail emu.log; exit 1; }
python3 my/h.py home c:327,361 w:1.5 s:start
