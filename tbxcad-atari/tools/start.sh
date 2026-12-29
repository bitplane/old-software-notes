#!/bin/bash
# tools/box bash start.sh [desk]   tbxCAD 2.2 demo in Hatari (mono ST, 4 MB, EmuTOS 1.4) on a hidden display
# (TBX_DISPLAY, default 177). Run in the box: tools/box env TBX_DISPLAY=N bash .../start.sh . It refuses a display that somebody else started.
# "dxf" starts the DXF converter TBX_DXF.PRG instead. C: = $W/c, made from the original disk image on the first run. "desk" boots the GEM desktop instead of the program.
D=${OLDCAD:-$(cd "$(dirname "$(readlink -f "$0")")/../../../../.." && pwd)}; W=$HOME/work/tbxcad-atari; N=${TBX_DISPLAY:-177}
export MTOOLS_SKIP_CHECK=1
mkdir -p $W/run/shots $W/unpack $W/c
if [ ! -f $W/c/TBX/TBX_DEMO.APP ]; then
  cp "$D/programs/tbxcad-atari/original/Floppyshop Product Demo 3908 (19xx)(Floppyshop).st" $W/unpack/disk-m.st
  # mtools needs a boot jump, a media byte and 1 reserved sector, which the Atari disk leaves empty (patched in the copy only)
  printf '\xeb\x3c\x90' | dd of=$W/unpack/disk-m.st conv=notrunc status=none
  printf '\x00\x02\x02\x01\x00\x02' | dd of=$W/unpack/disk-m.st bs=1 seek=11 conv=notrunc status=none
  printf '\xf9' | dd of=$W/unpack/disk-m.st bs=1 seek=21 conv=notrunc status=none
  mcopy -s -n -m -i $W/unpack/disk-m.st ::TBX $W/c/
fi
if DISPLAY=:$N xdpyinfo >/dev/null 2>&1; then
  kill -0 "$(cat $W/run/xvfb-$N.pid 2>/dev/null || echo 999999999)" 2>/dev/null || { echo "display :$N belongs to somebody else: set TBX_DISPLAY"; exit 1; }
else
  setsid Xvfb :$N -screen 0 1280x800x24 -nolisten tcp >$W/run/xvfb.log 2>&1 &
  echo $! > $W/run/xvfb-$N.pid; sleep 1
fi
auto=(--auto 'C:\TBX\TBX_DEMO.APP'); [ "$1" = desk ] && auto=(); [ "$1" = dxf ] && auto=(--auto 'C:\TBX\TBX_DXF.PRG')
setsid $D/tools/sandbox --display $N $W -- env SDL_AUDIODRIVER=dummy SDL_VIDEODRIVER=x11 /usr/bin/hatari --confirm-quit off \
  --tos $D/programs/st-cad-kidron/setup/emutos/emutos-512k-1.4/etos512us.img --machine st --memsize 4 --monitor mono --sound off --mousewarp off \
  --statusbar off --drive-led off --window --zoom 1 --borders off --frameskips 0 --fastfdc on \
  --printer $W/run/printer.out --harddrive $W/c "${auto[@]}" >$W/run/hatari.log 2>&1 &
echo $! > $W/run/hatari.pid
sleep ${TBX_BOOT:-20}
DISPLAY=:$N xdotool search --onlyvisible --class hatari 2>/dev/null | head -1 | while read w; do DISPLAY=:$N xdotool windowmove $w 0 0 windowfocus $w; done
