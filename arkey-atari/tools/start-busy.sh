#!/bin/bash
# tools/box bash start.sh [desk]   ARKEY demo (ARKEYD.PRG) in Hatari: mono ST, 4 MB, EmuTOS 1.4 US, hidden display.
# Settings: ARKDISP (165), W (~/work/arkey-atari), SHOP (the workshop, found from this script).
# C: = $W/c2 (the files of the disk, unpacked on the first run). "desk" boots the GEM desktop instead.
SHOP=${SHOP:-$(cd "$(dirname "$(readlink -f "$0")")/../../../../.." && pwd)}
W=${W:-$HOME/work/arkey-atari}; N=${ARKDISP:-165}; R=$W/run2
mkdir -p $R/shots
if [ ! -f $W/c2/ARKEYD.PRG ]; then
  # the floppy's boot sector says 0 reserved sectors, which mtools refuses: fix that in a copy
  mkdir -p $W/unpack $W/c2 && cp "$SHOP/programs/arkey-atari/original/Floppyshop Product Demo 0155 (19xx)(Floppyshop).st" $W/unpack/disk.st
  python3 -I -c 'import sys;b=bytearray(open(sys.argv[1],"rb").read());b[0:3]=b"\xeb\x3c\x90";b[14]=1;b[21]=0xf9;open(sys.argv[1],"wb").write(b)' $W/unpack/disk.st
  MTOOLS_SKIP_CHECK=1 mcopy -s -n -m -i $W/unpack/disk.st '::*' $W/c2/
fi
if ! DISPLAY=:$N xdpyinfo >/dev/null 2>&1; then
  setsid Xvfb :$N -screen 0 1280x800x24 -nolisten tcp >$R/xvfb.log 2>&1 &
  echo $! > $R/xvfb.pid; sleep 2
fi
auto=(--auto 'C:\ARKEYD.PRG'); [ "$1" = desk ] && auto=()
setsid $SHOP/tools/sandbox --display $N $W -- env SDL_AUDIODRIVER=dummy SDL_VIDEODRIVER=x11 /usr/bin/hatari --confirm-quit off \
  --tos $SHOP/programs/st-cad-kidron/setup/emutos/emutos-512k-1.4/etos512us.img --machine st --memsize 4 --monitor mono --sound off --mousewarp off \
  --statusbar off --drive-led off --window --zoom 1 --borders off --frameskips 8 --compatible off --cpu-exact off --fastfdc on \
  --printer $R/printer.out --harddrive $W/c2 "${auto[@]}" >$R/hatari.log 2>&1 &
echo $! > $R/hatari.pid
sleep 5
DISPLAY=:$N xdotool search --onlyvisible --class hatari 2>/dev/null | head -1 | while read w; do DISPLAY=:$N xdotool windowmove $w 0 0 windowfocus $w; done
