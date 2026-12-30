#!/bin/bash
# tools/box env SHOP=... bash start.sh : Xvfb :365 + Hatari (mono ST, 4 MB, EmuTOS 1.4 US), C: = W/st
W=${WORK:-~/work/tbxcad-atari}; N=365; S=${SHOP:?set SHOP to the workshop folder}
cd "$W" || exit 1
if ! DISPLAY=:$N xdpyinfo >/dev/null 2>&1; then
  setsid Xvfb :$N -screen 0 640x400x24 -nolisten tcp -extension GLX >xvfb.log 2>&1 &
  echo $! > xvfb.pid; sleep 1
fi
rm -f hatari.fifo; touch hatari.cfg
setsid $S/tools/sandbox --display $N "$W" -- env SDL_AUDIODRIVER=dummy hatari --configfile "$W/hatari.cfg" \
  --tos $S/programs/st-cad-kidron/setup/emutos/emutos-512k-1.4/etos512us.img --machine st --memsize 4 --monitor mono --sound off \
  --confirm-quit off --fullscreen --zoom 1 --borders off --frameskips 0 --statusbar off --drive-led off --mousewarp off --fastfdc on \
  --printer "$W/printer.out" --harddrive $W/st --avi-vcodec png --png-level 3 --avi-file "$W/rec.avi" \
  --cmd-fifo "$W/hatari.fifo" --auto 'C:\TBX\TBX_DEMO.APP' >hatari.log 2>&1 &
echo $! > hatari.pid
sleep ${BOOT:-20}
