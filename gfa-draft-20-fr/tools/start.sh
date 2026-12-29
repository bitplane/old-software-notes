#!/bin/bash
# tools/box timeout 90 bash start.sh [mono|rgb] [C:\PATH\PROG.PRG] [TOSIMAGE]
# Starts Hatari on the hidden display $GFA_DISPLAY with $GFA_WORK/c as hard disk C: and waits for the program.
D=${OLDCAD:-~/oldcad-data}; W=${GFA_WORK:-$HOME/work/gfa-draft-20-fr}; N=${GFA_DISPLAY:-224}; mkdir -p $W/shots $W/st
DISPLAY=:$N xdpyinfo >/dev/null 2>&1 || { setsid Xvfb :$N -screen 0 1280x800x24 -nolisten tcp >$W/st/xvfb.log 2>&1 & echo $! >$W/st/xvfb.pid; sleep 1; }
auto=(); [ -n "$2" ] && auto=(--auto "$2")
TOS=${3:-$D/programs/st-cad-kidron/setup/emutos/emutos-512k-1.4/etos512us.img}
setsid $D/tools/sandbox --display $N $W -- env SDL_AUDIODRIVER=dummy SDL_VIDEODRIVER=x11 /usr/bin/hatari --confirm-quit off \
  --tos $TOS --machine st --memsize 4 --monitor ${1:-mono} --sound off --mousewarp off --statusbar off --drive-led off --window --zoom 1 \
  --borders off --frameskips 0 --fastfdc on --harddrive $W/c $EXTRA "${auto[@]}" >$W/st/hatari.log 2>&1 &
echo $! > $W/st/hatari.pid
sleep ${BOOT:-9}
DISPLAY=:$N xdotool search --onlyvisible --class hatari 2>/dev/null | head -1 | while read w; do DISPLAY=:$N xdotool windowmove $w 0 0 windowfocus $w; done
rm -f $W/st/position
DISPLAY=:$N import -window root -crop 640x400+0+0 +repage $W/shots/boot.png
