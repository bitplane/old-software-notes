#!/bin/bash
# tools/box bash start.sh [desk]   ESCAD A.63 in Hatari (mono ST, 4 MB, EmuTOS 1.4) on hidden display :$ESCAD_DISPLAY (default 133).
# C: = $W/c, made from the original floppy image on the first run. "desk" boots the GEM desktop, "dxf" the DXF<>MOD converter.
N=${ESCAD_DISPLAY:-133}; case $N in 0|1) echo "refusing display :$N" >&2; exit 2;; esac
D=${WORKSHOP:-$(cd "$(dirname "$(readlink -f "$0")")/../../../../.." && pwd)}; W=${ESCAD_WORK:-$HOME/work/escad-atari}
mkdir -p $W/run/shots $W/unpack/disk
if [ ! -f $W/c/ESCAD/ESCAD.PRG ]; then
  ( cd $W/unpack && cp "$D/programs/escad-atari/original/Floppyshop Art 4427 (19xx)(Floppyshop).st" esc-bpb.st &&
    # the image's boot sector has 0 reserved sectors and media byte 0, which mtools refuses: fix both in our copy
    printf '\001\000' | dd of=esc-bpb.st bs=1 seek=14 conv=notrunc status=none &&
    printf '\371' | dd of=esc-bpb.st bs=1 seek=21 conv=notrunc status=none &&
    MTOOLS_SKIP_CHECK=1 mcopy -s -n -m -i esc-bpb.st '::ESCAD' disk/ && mkdir -p $W/c && cp -a disk/ESCAD $W/c/ )
fi
if ! DISPLAY=:$N xdpyinfo >/dev/null 2>&1; then
  setsid Xvfb :$N -screen 0 1280x800x24 -nolisten tcp >$W/run/xvfb.log 2>&1 &
  echo $! > $W/run/xvfb.pid; sleep 1
fi
auto=(--auto 'C:\ESCAD\ESCAD.PRG'); [ "$1" = desk ] && auto=()
[ "$1" = dxf ] && auto=(--auto 'C:\ESCAD\DXF\DXF2MOD.PRG')
setsid $D/tools/sandbox --display $N $W -- env SDL_AUDIODRIVER=dummy SDL_VIDEODRIVER=x11 /usr/bin/hatari --confirm-quit off \
  --tos $D/programs/st-cad-kidron/setup/emutos/emutos-512k-1.4/etos512us.img --machine st --memsize 4 --monitor mono --sound off --mousewarp off \
  --statusbar off --drive-led off --window --zoom 1 --borders off --frameskips 0 --fastfdc on $HATARI_OPTS \
  --printer $W/run/printer.out --harddrive $W/c "${auto[@]}" >$W/run/hatari.log 2>&1 &
echo $! > $W/run/hatari.pid
sleep 10
DISPLAY=:$N xdotool search --onlyvisible --class hatari 2>/dev/null | head -1 | while read w; do DISPLAY=:$N xdotool windowmove $w 0 0 windowfocus $w; done
