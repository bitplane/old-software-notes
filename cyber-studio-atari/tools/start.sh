#!/bin/bash
# tools/box bash start.sh [desk]   CAD-3D 2.02 in Hatari (mono ST, 4 MB, EmuTOS 1.4) on hidden display :120.
# C: = $W/c, made from the original zip on the first run. "desk" boots the GEM desktop instead of the program.
# At the Cybermate warning click Continue: tools/box bash d.sh home c:271,240
D=$(cd "$(dirname "$(readlink -f "$0")")/../../../../.." && pwd); W=${CAD3D_WORK:-$HOME/work/cyber-studio-atari}
mkdir -p $W/run/shots $W/unpack
if [ ! -f $W/c/CAD3D2.PRG ]; then
  ( cd $W/unpack && unzip -o -q $D/programs/cyber-studio-atari/original/cad3d_2.zip && mkdir -p $W/c && cd cad3d_2 && find . -type f ! -name DESKTOP.INF -exec cp --parents {} $W/c/ \; )
fi
if ! DISPLAY=:120 xdpyinfo >/dev/null 2>&1; then
  setsid Xvfb :120 -screen 0 1280x800x24 -nolisten tcp >$W/run/xvfb.log 2>&1 &
  echo $! > $W/run/xvfb.pid; sleep 1
fi
auto=(--auto 'C:\CAD3D2.PRG'); [ "$1" = desk ] && auto=()
setsid $D/tools/sandbox --display 120 $W -- env SDL_AUDIODRIVER=dummy SDL_VIDEODRIVER=x11 /usr/bin/hatari --confirm-quit off \
  --tos $D/programs/st-cad-kidron/setup/emutos/emutos-512k-1.4/etos512us.img --machine st --memsize 4 --monitor ${CAD3D_MON:-mono} ${CAD3D_RES:+--tos-res $CAD3D_RES} --sound off --mousewarp off \
  --statusbar off --drive-led off --window --zoom 1 --borders off --frameskips 0 --fastfdc on \
  --printer $W/run/printer.out --harddrive $W/c "${auto[@]}" >$W/run/hatari.log 2>&1 &
echo $! > $W/run/hatari.pid
sleep 10
DISPLAY=:120 xdotool search --onlyvisible --class hatari 2>/dev/null | head -1 | while read w; do DISPLAY=:120 xdotool windowmove $w 0 0 windowfocus $w; done
