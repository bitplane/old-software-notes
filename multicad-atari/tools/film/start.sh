#!/usr/bin/env bash
# In the box:  tools/box bash ~/work/multicad-atari/scripts/start.sh
# MultiCAD 1.30 on Hatari, EmuTOS 1.3, mono 640x400, work/st as drive C, display 358. WS = the workshop.
set -eu
W=~/work/multicad-atari; ws=${WS:?}
rom=$ws/shared/emutos/original/emutos/x/emutos-1024k-1.3/etos1024k.img
cd "$W"; mkdir -p home; rm -f hatari.fifo; touch hatari.cfg
[ -f st/MULTICPD.PRG ] || python3 -I "$ws/programs/multicad-atari/new/notes/tools/fat.py" "$ws/programs/multicad-atari/original/Floppyshop Art 4642 (19xx)(Floppyshop).st" "$W/st" >unpack.log
if ! DISPLAY=:358 xdpyinfo >/dev/null 2>&1; then
    setsid Xvfb :358 -screen 0 640x400x24 -nolisten tcp -extension GLX >xvfb.log 2>&1 </dev/null & echo $! > xvfb.pid
    for i in $(seq 40); do DISPLAY=:358 xdpyinfo >/dev/null 2>&1 && break; sleep 0.25; done
fi
SDL_AUDIODRIVER=dummy setsid $ws/tools/sandbox --display 358 $W -- env SDL_RENDER_DRIVER=software SDL_FRAMEBUFFER_ACCELERATION=0 SDL_AUDIODRIVER=dummy hatari --configfile $W/hatari.cfg --tos $rom \
    --machine st --memsize 4 --monitor mono --sound off --crop on --avi-vcodec png --png-level 1 --avi-file $W/take.avi --confirm-quit off \
    --fullscreen --zoom 1 --statusbar off --drive-led off --mousewarp off --fastfdc on \
    --printer $W/printer.out --rs232-in /dev/null --rs232-out $W/plotter.out \
    --cmd-fifo $W/hatari.fifo --harddrive $W/st --auto 'C:\MULTICPD.PRG' >hatari.log 2>&1 </dev/null &
echo $! > hatari.pid
sleep 12; DISPLAY=:358 import -window root shots/start.png
