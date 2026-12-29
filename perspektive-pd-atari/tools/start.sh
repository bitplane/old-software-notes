#!/bin/bash
# tools/box bash start.sh [desk]   Perspektive 1.1 (HIDDEN.PRG) in Hatari (mono ST, 4 MB, EmuTOS 1.4) on hidden display :146.
# C: = $W/c, a copy of the original folder made on the first run. "desk" boots the GEM desktop instead.
D=~/oldcad-data; W=${WORK:-$HOME/tmp/oc-learn-perspektive-pd-atari}
mkdir -p $W/run/shots $W/c
[ -f $W/c/HIDDEN.PRG ] || cp $D/programs/perspektive-pd-atari/original/HIDDEN/* $W/c/
if ! DISPLAY=:146 xdpyinfo >/dev/null 2>&1; then
  setsid Xvfb :146 -screen 0 1280x800x24 -nolisten tcp >$W/run/xvfb.log 2>&1 &
  echo $! > $W/run/xvfb.pid; sleep 1
fi
auto=(--auto 'C:\HIDDEN.PRG'); [ "$1" = desk ] && auto=()
setsid $D/tools/sandbox --display 146 $W -- env SDL_AUDIODRIVER=dummy SDL_VIDEODRIVER=x11 /usr/bin/hatari --confirm-quit off \
  --tos $D/programs/st-cad-kidron/setup/emutos/emutos-512k-1.4/etos512us.img --machine st --memsize 4 --monitor mono --sound off --mousewarp off \
  --statusbar off --drive-led off --window --zoom 1 --borders off --frameskips 0 --fastfdc on \
  --printer $W/run/printer.out --harddrive $W/c "${auto[@]}" >$W/run/hatari.log 2>&1 &
echo $! > $W/run/hatari.pid
sleep 8
DISPLAY=:146 xdotool search --onlyvisible --class hatari 2>/dev/null | head -1 | while read w; do DISPLAY=:146 xdotool windowmove $w 0 0 windowfocus $w; done
