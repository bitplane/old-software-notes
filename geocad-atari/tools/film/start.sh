#!/bin/bash
# tools/box bash start.sh - Xvfb + Hatari (Atari ST, 4 MB, mono 640x400, EmuTOS 1.3, 32 MHz), GeoCAD autostarted from C:.
# Set SHOP to the workshop folder, WORK to a scratch folder, N to a free hidden display.
W=${WORK:?set WORK to the scratch folder}; N=${N:-363}; S=${SHOP:?set SHOP to the workshop folder}
P=$S/programs/geocad-atari
rom=$S/shared/emutos/original/emutos/x/emutos-1024k-1.3/etos1024k.img
mkdir -p $W/shots $W/home $W/st $W/out; cd "$W" || exit 1; touch home/hatari.cfg
if [ ! -d st/GEOCAD ]; then
  mkdir -p unpack; unzip -q -o $P/original/CCE_1097.ZIP -d unpack; chmod -R u+rwX unpack
  cp -r unpack/CCE_1097.PD/GEOCAD st/GEOCAD; cp $P/new/notes/tools/GEOCAD.INF st/GEOCAD/GEOCAD.INF
fi
if ! DISPLAY=:$N xdpyinfo >/dev/null 2>&1; then
  setsid Xvfb :$N -screen 0 640x400x24 -nolisten tcp -extension GLX >xvfb.log 2>&1 </dev/null &
  echo $! > xvfb.pid; sleep 1
fi
rm -f hatari.fifo
setsid timeout 3000 $S/tools/sandbox --display $N "$W" -- env SDL_AUDIODRIVER=dummy hatari --configfile "$W/home/hatari.cfg" \
  --tos $rom --machine st --memsize 4 --monitor mono --sound off --cpuclock 32 --confirm-quit off --fullscreen --zoom 1 \
  --borders off --frameskips 0 --statusbar off --drive-led off --mousewarp off --fastfdc on \
  --printer "$W/printer.out" --harddrive $W/st --avi-vcodec png --png-level 3 --avi-file "$W/rec.avi" \
  --cmd-fifo "$W/hatari.fifo" --auto 'C:\GEOCAD\GEO.PRG' >hatari.log 2>&1 </dev/null &
echo $! > hatari.pid
sleep 14
