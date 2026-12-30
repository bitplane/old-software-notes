#!/bin/bash
# tools/box bash start.sh - Xvfb :$N + Hatari (colour ST, medium resolution, 4 MB, EmuTOS 1.4 US). A: = repaired floppy copy, C: = W/st
W=${WORK:-~/work/t-cad-y-atari}; N=${N:-357}
S=${SHOP:?set SHOP to the workshop folder}
cd "$W" || exit 1
if ! DISPLAY=:$N xdpyinfo >/dev/null 2>&1; then
  setsid Xvfb :$N -screen 0 640x400x24 -nolisten tcp -extension GLX >xvfb.log 2>&1 &
  echo $! > xvfb.pid; sleep 1
fi
rm -f hatari.fifo; touch hatari.cfg
auto=(--auto 'A:\T_CAD_Y\T_CAD_Y.PRG')
setsid $S/tools/sandbox --display $N "$W" -- env SDL_AUDIODRIVER=dummy hatari --configfile "$W/hatari.cfg" \
  --tos $S/programs/st-cad-kidron/setup/emutos/emutos-512k-1.4/etos512us.img --machine st --memsize 4 --monitor rgb --tos-res med --sound off \
  --confirm-quit off --fullscreen --zoom 1 --borders off --frameskips 0 --statusbar off --drive-led off --mousewarp off --fastfdc on \
  --printer "$W/printer.out" --disk-a $W/a.st --protect-floppy off --harddrive $W/st --avi-vcodec png --png-level 3 --avi-file "$W/rec.avi" \
  --cmd-fifo "$W/hatari.fifo" "${auto[@]}" >hatari.log 2>&1 &
echo $! > hatari.pid
sleep 9
