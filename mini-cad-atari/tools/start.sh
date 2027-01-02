#!/bin/bash
# tools/box bash programs/mini-cad-atari/new/notes/tools/start.sh [DISPLAYNUMBER]
# Mini-CAD (B200.PRG) in Hatari: colour ST, medium resolution, 4 MB, EmuTOS 1.4 US. The program starts by itself.
# C: = $W/c, made on the first run from programs/mini-cad-atari/original with upper-case names. W and D can be set.
N=${1:-569}
D=${D:-$(cd "$(dirname "$0")/../../../../.." && pwd)}
W=${W:-~/work/mini-cad-atari}
mkdir -p $W/run/shots $W/c
if [ ! -f $W/c/B200.PRG ]; then for f in $D/programs/mini-cad-atari/original/*; do n=$(basename "$f"); cp "$f" "$W/c/${n^^}"; done; fi
if ! DISPLAY=:$N xdpyinfo >/dev/null 2>&1; then
  setsid Xvfb :$N -screen 0 1280x800x24 -nolisten tcp >$W/run/xvfb.log 2>&1 &
  echo $! > $W/run/xvfb.pid; sleep 1
fi
rm -f $W/run/cmd
setsid $D/tools/sandbox --display $N $W -- env SDL_AUDIODRIVER=dummy SDL_VIDEODRIVER=x11 /usr/bin/hatari --confirm-quit off \
  --tos $D/programs/st-cad-kidron/setup/emutos/emutos-512k-1.4/etos512us.img --machine st --memsize 4 --monitor rgb --tos-res med \
  --sound off --mousewarp off --statusbar off --drive-led off --window --zoom 1 --borders off --frameskips 0 \
  --cmd-fifo $W/run/cmd --harddrive $W/c --auto 'C:\B200.PRG' >$W/run/hatari.log 2>&1 &
echo $! > $W/run/hatari.pid
sleep 10
DISPLAY=:$N xdotool search --onlyvisible --class hatari 2>/dev/null | head -1 | while read w; do DISPLAY=:$N xdotool windowmove $w 0 0 windowfocus $w; done
echo 0 0 > $W/run/position-$N
