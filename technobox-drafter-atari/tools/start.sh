#!/bin/bash
# tools/box bash programs/technobox-drafter-atari/new/notes/tools/start.sh [run|desk] [MEMSIZE_MB, default 4]   Technobox Drafter 2.0 demo in Hatari (mono ST, 4 MB, EmuTOS 1.4 US), hidden display :141.
# C: = $W/c, made from the original zip on the first run. "desk" boots the GEM desktop instead of the program.
D=${OLDCAD:-$(cd "$(dirname "$(readlink -f "$0")")/../../../../.." && pwd)}; W=${TBD_WORK:-$HOME/work/technobox-drafter-atari}
mkdir -p $W/run/shots $W/unpack
if [ ! -f $W/c/TBDRAFT/TBDRAFT.PRG ]; then
  ( cd $W/unpack && unzip -o -q $D/programs/technobox-drafter-atari/original/CCE_0148.ZIP && chmod -R u+rwX . &&
    mkdir -p $W/c && cp -r CCE_0148.PD/. $W/c/ )
fi
if ! DISPLAY=:141 xdpyinfo >/dev/null 2>&1; then
  setsid Xvfb :141 -screen 0 1280x800x24 -nolisten tcp >$W/run/xvfb.log 2>&1 &
  echo $! > $W/run/xvfb.pid; sleep 1
fi
auto=(--auto 'C:\TBDRAFT\TBDRAFT.PRG'); [ "$1" = desk ] && auto=()
setsid $D/tools/sandbox --display 141 $W -- env SDL_AUDIODRIVER=dummy SDL_VIDEODRIVER=x11 /usr/bin/hatari --confirm-quit off \
  --tos $D/programs/st-cad-kidron/setup/emutos/emutos-512k-1.4/etos512us.img --machine st --memsize ${2:-4} --monitor mono --sound off --mousewarp off \
  --statusbar off --drive-led off --window --zoom 1 --borders off --frameskips 0 --fastfdc on \
  --printer $W/run/printer.out --harddrive $W/c "${auto[@]}" >$W/run/hatari.log 2>&1 &
echo $! > $W/run/hatari.pid
sleep 12
DISPLAY=:141 xdotool search --onlyvisible --class hatari 2>/dev/null | head -1 | while read w; do DISPLAY=:141 xdotool windowmove $w 0 0 windowfocus $w; done
