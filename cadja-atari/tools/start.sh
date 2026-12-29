#!/bin/bash
# tools/box bash start.sh        CADja 1.2 demo in Hatari (mono ST, 4 MB, EmuTOS 1.4) on a hidden display (163).
# C: = $CADJA_WORK/disk, made from the original zip on the first run; the program sits in its root and is auto-started.
# Start-up screens are clicked through (NEU, sheet box O K): it ends at the menu screen, A4 landscape, 1:1, mm.
# Then: tools/box bash d.sh CMD...     Stop: tools/box bash stop.sh [all]
D=${OLDCAD:-~/oldcad-data}; W=${CADJA_WORK:-$HOME/tmp/oc-learn-cadja-atari}; N=${CADJA_DISPLAY:-163}
H=$(dirname "$(readlink -f "$0")")
mkdir -p $W/run/shots $W/disk
[ -f $W/disk/CADJA_D.PRG ] || ( cd $W/disk && unzip -o -q $D/programs/cadja-atari/original/de_066.zip && chmod -R u+rw,go+r . )
if ! DISPLAY=:$N xdpyinfo >/dev/null 2>&1; then
  setsid Xvfb :$N -screen 0 1280x800x24 -nolisten tcp >$W/run/xvfb.log 2>&1 &
  echo $! > $W/run/xvfb.pid; sleep 1
fi
setsid $D/tools/sandbox --display $N $W -- env SDL_AUDIODRIVER=dummy SDL_VIDEODRIVER=x11 /usr/bin/hatari --confirm-quit off \
  --tos $D/programs/st-cad-kidron/setup/emutos/emutos-512k-1.4/etos512us.img --machine st --memsize 4 --monitor mono --sound off --mousewarp off \
  --statusbar off --drive-led off --window --zoom 1 --borders off --frameskips 0 --fastfdc on \
  --printer $W/run/printer.out --harddrive $W/disk --auto 'C:\CADJA_D.PRG' >$W/run/hatari.log 2>&1 &
echo $! > $W/run/hatari.pid
sleep 12
DISPLAY=:$N xdotool search --onlyvisible --class hatari 2>/dev/null | head -1 | while read w; do DISPLAY=:$N xdotool windowmove $w 0 0 windowfocus $w; done
[ "$1" = bare ] || python3 -I $H/drive.py home w:1 c:240,232 w:2 c:389,270 w:3
