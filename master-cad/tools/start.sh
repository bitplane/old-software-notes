#!/usr/bin/env bash
# Run inside the box:  tools/box bash $HOME/work/master-cad/scripts/start.sh [PROGRAM|desktop]
# Master CAD on Hatari, EmuTOS 1.3, mono 640x400, work/st as drive C. Display 124.
set -eu
W=$HOME/work/master-cad
ws=${OLDCAD_WS:-$(cat $W/ws.path)}   # the workshop; prepare.sh writes it
rom=$ws/shared/emutos/original/emutos/x/emutos-1024k-1.3/etos1024k.img
prog=${1:-DESIGN.PRG}
auto=(--auto "C:\\$prog"); [ "$prog" = desktop ] && auto=()
cd $W; mkdir -p home; touch hatari.cfg
if ! DISPLAY=:124 xdpyinfo >/dev/null 2>&1; then
    setsid Xvfb :124 -screen 0 640x400x24 -nolisten tcp >xvfb.log 2>&1 </dev/null & echo $! > xvfb.pid
    for i in $(seq 40); do DISPLAY=:124 xdpyinfo >/dev/null 2>&1 && break; sleep 0.25; done
fi
SDL_AUDIODRIVER=dummy setsid $ws/tools/sandbox --display 124 $W -- hatari --configfile $W/hatari.cfg --tos $rom \
    --machine st --memsize 4 --monitor mono --sound off --confirm-quit off \
    --fullscreen --zoom 1 --statusbar off --drive-led off --mousewarp off --fastfdc on \
    --printer $W/printer.out --rs232-in /dev/null --rs232-out $W/plotter.out \
    --cmd-fifo $W/hatari.fifo ${HOPTS:-} --harddrive $W/st "${auto[@]}" >hatari.log 2>&1 </dev/null &
echo $! > hatari.pid
