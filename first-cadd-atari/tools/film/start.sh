#!/bin/bash
# tools/box bash start.sh   First CADD 1.0 in Hatari (mono ST, 4 MB, EmuTOS 1.4 US) on hidden display :306
S=$(dirname "$(readlink -f "$0")"); W=${FC_WORK:-~/work/first-cadd-atari}; D=$(cd "$S/../../../../.." && pwd)
mkdir -p $W/run $W/clips $W/shots $W/voice $W/unpack $W/disk
if [ ! -f $W/c/FCADD/CADD.PRG ]; then
  ( cd $W/unpack && timeout 60 unzip -o -q $D/programs/first-cadd-atari/original/first_cadd_1_0_generic_software.zip ) &&
  timeout 60 python3 -I $S/stx2st.py $W/unpack/first_cadd_1_0_generic_software.stx $W/disk/first.st && mkdir -p $W/c/FCADD &&
  MTOOLS_SKIP_CHECK=1 timeout 60 mcopy -s -n -i $W/disk/first.st '::*' $W/c/FCADD/
fi
if ! DISPLAY=:306 xdpyinfo >/dev/null 2>&1; then
  setsid timeout 14000 Xvfb :306 -screen 0 1280x800x24 -nolisten tcp >$W/run/xvfb.log 2>&1 &
  echo $! > $W/run/xvfb.pid; sleep 2
fi
rm -f $W/run/fifo
setsid timeout 10000 $D/tools/sandbox --display 306 $W -- env SDL_AUDIODRIVER=dummy SDL_VIDEODRIVER=x11 /usr/bin/hatari --confirm-quit off \
  --tos $D/programs/st-cad-kidron/setup/emutos/emutos-512k-1.4/etos512us.img --machine st --memsize 4 --monitor mono --sound off --mousewarp off \
  --statusbar off --drive-led off --window --zoom 1 --borders off --frameskips 0 --fastfdc on --crop on \
  --avi-vcodec png --png-level 1 --cmd-fifo $W/run/fifo \
  --printer $W/run/printer.out --harddrive $W/c --auto 'C:\FCADD\CADD.PRG' >$W/run/hatari.log 2>&1 &
echo $! > $W/run/hatari.pid
sleep 20
DISPLAY=:306 timeout 20 xdotool search --onlyvisible --class hatari 2>/dev/null | head -1 | while read w; do DISPLAY=:306 xdotool windowmove $w 0 0 windowfocus $w; done
