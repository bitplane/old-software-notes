#!/bin/bash
# tools/box bash start.sh [desk]   T-CAD-Y in Hatari (colour ST, medium resolution, 4 MB, EmuTOS 1.4 US) on hidden display :136.
# Work folder $TCAD_WORK (default ~/work/t-cad-y-atari): a.st = floppy copy, c/ = drive C: (save drawings there),
# run/ = logs, pid files, screenshots. "desk" boots the GEM desktop instead of starting the program.
SHOP=${OLDCAD_SHOP:-$(cd "$(dirname "$(readlink -f "$0")")/../../../../.." && pwd)}
W=${TCAD_WORK:-$HOME/work/t-cad-y-atari}
mkdir -p $W/run/shots $W/c
# The disk image as preserved does not run (see how-to.md, "Repair"). Put byte FF back in two file names on our copy.
if [ ! -f $W/a.st ]; then
  cp "$SHOP/programs/t-cad-y-atari/original/Floppyshop Art 3486 (19xx)(Floppyshop).st" $W/a.st
  for o in 10017 10021 10049 10053; do printf '\xff' | dd of=$W/a.st bs=1 seek=$o conv=notrunc status=none; done
fi
if ! DISPLAY=:136 xdpyinfo >/dev/null 2>&1; then
  setsid Xvfb :136 -screen 0 1280x800x24 -nolisten tcp >$W/run/xvfb.log 2>&1 &
  echo $! > $W/run/xvfb.pid; sleep 1
fi
auto=(--auto 'A:\T_CAD_Y\T_CAD_Y.PRG'); [ "$1" = desk ] && auto=()
setsid $SHOP/tools/sandbox --display 136 $W -- env SDL_AUDIODRIVER=dummy SDL_VIDEODRIVER=x11 /usr/bin/hatari --confirm-quit off \
  --tos $SHOP/programs/st-cad-kidron/setup/emutos/emutos-512k-1.4/etos512us.img --machine st --memsize 4 --monitor rgb --tos-res med --sound off --mousewarp off \
  --statusbar off --drive-led off --window --zoom 1 --borders off --frameskips 0 --fastfdc on \
  --printer $W/run/printer.out --disk-a $W/a.st --protect-floppy off --harddrive $W/c "${auto[@]}" >$W/run/hatari.log 2>&1 &
echo $! > $W/run/hatari.pid
sleep 10
DISPLAY=:136 xdotool search --onlyvisible --class hatari 2>/dev/null | head -1 | while read w; do DISPLAY=:136 xdotool windowmove $w 0 0 windowfocus $w; done
