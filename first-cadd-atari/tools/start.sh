#!/bin/bash
# tools/box bash start.sh [desk]   First CADD 1.0 in Hatari (mono ST, 4 MB, EmuTOS 1.4 US) on hidden display :138.
# C: = $W/c (the program's files copied into C:\FCADD on the first run). "desk": GEM desktop only.
S=$(dirname "$(readlink -f "$0")"); D=${OLDCAD:-$(cd "$S/../../../../.." && pwd)}; W=${FC_WORK:-$HOME/work/first-cadd-atari}
mkdir -p $W/run/shots $W/unpack $W/disk
if [ ! -f $W/c/FCADD/CADD.PRG ]; then
  ( cd $W/unpack && unzip -o -q $D/programs/first-cadd-atari/original/first_cadd_1_0_generic_software.zip ) &&
  python3 -I $S/stx2st.py $W/unpack/first_cadd_1_0_generic_software.stx $W/disk/first.st && mkdir -p $W/c/FCADD &&
  MTOOLS_SKIP_CHECK=1 mcopy -s -n -i $W/disk/first.st '::*' $W/c/FCADD/
fi
if ! DISPLAY=:138 xdpyinfo >/dev/null 2>&1; then
  setsid Xvfb :138 -screen 0 1280x800x24 -nolisten tcp >$W/run/xvfb.log 2>&1 &
  echo $! > $W/run/xvfb.pid; sleep 1
fi
auto=(--auto 'C:\FCADD\CADD.PRG'); [ "$1" = desk ] && auto=()
setsid $D/tools/sandbox --display 138 $W -- env SDL_AUDIODRIVER=dummy SDL_VIDEODRIVER=x11 /usr/bin/hatari --confirm-quit off \
  --tos $D/programs/st-cad-kidron/setup/emutos/emutos-512k-1.4/etos512us.img --machine st --memsize 4 --monitor mono --sound off --mousewarp off \
  --statusbar off --drive-led off --window --zoom 1 --borders off --frameskips 0 --fastfdc on \
  --printer $W/run/printer.out --harddrive $W/c "${auto[@]}" >$W/run/hatari.log 2>&1 &
echo $! > $W/run/hatari.pid
sleep 10
DISPLAY=:138 xdotool search --onlyvisible --class hatari 2>/dev/null | head -1 | while read w; do DISPLAY=:138 xdotool windowmove $w 0 0 windowfocus $w; done
