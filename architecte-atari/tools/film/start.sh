#!/bin/bash
# tools/box env SHOP=<workshop> bash start.sh [keep] : Xvfb :400 + Hatari (mono ST, 4 MB, EmuTOS 1.4 US). C: = W/st, the
# program's own files (no DESK1.ACC). "keep" leaves C: as the last run left it (opening the saved plan again).
W=${WORK:-~/work/architecte-atari}; N=400; S=${SHOP:?set SHOP to the workshop folder}
cd "$W" || exit 1
if [ "$1" != keep ]; then mkdir -p run/old/$$; find st -maxdepth 1 -type f \( -iname '*.des' -o -iname 'sejour*' -o -iname 'isoloir*' -o -iname 'SURE*' \) -exec mv -t run/old/$$ {} +; cp clean/COMPLIB.DIR clean/COMPLIB.ELM st/; fi
if ! DISPLAY=:$N xdpyinfo >/dev/null 2>&1; then
  setsid Xvfb :$N -screen 0 640x400x24 -nolisten tcp -extension GLX >xvfb.log 2>&1 </dev/null &
  echo $! > xvfb.pid; sleep 1
fi
rm -f hatari.fifo; touch hatari.cfg
setsid $S/tools/sandbox --display $N "$W" -- env SDL_AUDIODRIVER=dummy timeout 1700 hatari --configfile "$W/hatari.cfg" \
  --tos $S/programs/st-cad-kidron/setup/emutos/emutos-512k-1.4/etos512us.img --machine st --memsize 4 --monitor mono --sound off \
  --confirm-quit off --fullscreen --zoom 1 --borders off --frameskips 0 --statusbar off --drive-led off --mousewarp off --fastfdc on \
  --disk-a "$W/a.st" --printer "$W/printer.out" --harddrive $W/st --avi-vcodec png --png-level 1 --avi-file "$W/${AVI:-take.avi}" \
  --cmd-fifo "$W/hatari.fifo" --auto 'C:\ARCOS.PRG' >hatari.log 2>&1 </dev/null &
echo $! > hatari.pid
sleep ${BOOT:-12}
