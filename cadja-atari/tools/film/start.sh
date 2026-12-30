#!/bin/bash
# tools/box env SHOP=<workshop> bash start.sh : Xvfb :376 + Hatari (mono ST, 4 MB, EmuTOS 1.4 US), C: = W/st (the demo's files)
W=${WORK:-~/work/cadja-atari}; N=376; S=${SHOP:?set SHOP to the workshop folder}
cd "$W" || exit 1
if ! DISPLAY=:$N xdpyinfo >/dev/null 2>&1; then
  setsid Xvfb :$N -screen 0 640x400x24 -nolisten tcp -extension GLX >xvfb.log 2>&1 </dev/null &
  echo $! > xvfb.pid; sleep 1
fi
rm -f hatari.fifo; touch hatari.cfg
setsid $S/tools/sandbox --display $N "$W" -- env SDL_AUDIODRIVER=dummy timeout 1500 hatari --configfile "$W/hatari.cfg" \
  --tos $S/programs/st-cad-kidron/setup/emutos/emutos-512k-1.4/etos512us.img --machine st --memsize 4 --monitor mono --sound off \
  --confirm-quit off --fullscreen --zoom 1 --borders off --frameskips 0 --statusbar off --drive-led off --mousewarp off --fastfdc on \
  --printer "$W/printer.out" --harddrive $W/st --avi-vcodec png --png-level 1 --avi-file "$W/take.avi" \
  --cmd-fifo "$W/hatari.fifo" --auto 'C:\CADJA_D.PRG' >hatari.log 2>&1 </dev/null &
echo $! > hatari.pid
sleep ${BOOT:-14}
