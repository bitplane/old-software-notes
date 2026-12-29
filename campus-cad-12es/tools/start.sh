#!/bin/bash
# tools/box bash start.sh [desk]   Campus CAD 1.2a in Hatari (mono ST, 4 MB, EmuTOS 1.4) on hidden display :122.
# C: = $W/c, made from the original zip on the first run. "desk" boots the GEM desktop instead of the program.
# Wait for the "ABRIR UN PLANO" box, then drive with: tools/box bash d.sh home CMD...
D=${WORKSHOP:-~/oldcad-data}; W=${CAMPUS_WORK:-$HOME/work/campus-cad-12es}
mkdir -p $W/run/shots $W/unpack
if [ ! -f $W/c/CAMPUS/CAMPUS.PRG ]; then
  ( cd $W/unpack && unzip -o -q $D/programs/campus-cad-12es/original/campus_cad_1_2es_burosoft_sa.zip && hmsa campus_cad_1_2es_burosoft_sa.msa &&
    mkdir -p $W/c && MTOOLS_SKIP_CHECK=1 mcopy -s -n -i campus_cad_1_2es_burosoft_sa.st '::*' $W/c/ )
fi
if ! DISPLAY=:122 xdpyinfo >/dev/null 2>&1; then
  setsid Xvfb :122 -screen 0 1280x800x24 -nolisten tcp >$W/run/xvfb.log 2>&1 &
  echo $! > $W/run/xvfb.pid; sleep 1
fi
auto=(--auto "${2:-C:\CAMPUS\CAMPUS.PRG}"); [ "$1" = desk ] && auto=()
setsid $D/tools/sandbox --display 122 $W -- env SDL_AUDIODRIVER=dummy SDL_VIDEODRIVER=x11 /usr/bin/hatari --confirm-quit off \
  --tos $D/programs/st-cad-kidron/setup/emutos/emutos-512k-1.4/etos512us.img --machine st --memsize 4 --monitor mono --sound off --mousewarp off \
  --statusbar off --drive-led off --window --zoom 1 --borders off --frameskips 0 --fastfdc on \
  --printer $W/run/printer.out --harddrive $W/c "${auto[@]}" >$W/run/hatari.log 2>&1 &
echo $! > $W/run/hatari.pid
sleep 10
DISPLAY=:122 xdotool search --onlyvisible --class hatari 2>/dev/null | head -1 | while read w; do DISPLAY=:122 xdotool windowmove $w 0 0 windowfocus $w; done
