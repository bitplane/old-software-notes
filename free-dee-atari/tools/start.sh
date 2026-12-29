#!/bin/bash
# tools/box bash start.sh [desk]   Free Dee in Hatari (mono ST, 4 MB, EmuTOS 1.4) on hidden display :142.
# C: = $W/c, a copy of programs/free-dee-atari/original made on the first run. "desk" boots the GEM desktop instead.
# W (work folder) may be set; D (the workshop) is found from where this script is.
D=${D:-$(cd "$(dirname "$(readlink -f "$0")")/../../../../.." && pwd)}; W=${W:-$HOME/work/free-dee-atari}
. $D/shared/tools/hidden-display.sh
mkdir -p $W/run/shots $W/c
[ -f $W/c/freedee.prg ] || { cp $D/programs/free-dee-atari/original/* $W/c/; chmod u+w $W/c/*; }
if ! DISPLAY=:142 xdpyinfo >/dev/null 2>&1; then
  setsid Xvfb :142 -screen 0 1280x800x24 -nolisten tcp >$W/run/xvfb.log 2>&1 &
  echo $! > $W/run/xvfb.pid
fi
hidden_ready 142 || exit 1
auto=(--auto 'C:\FREEDEE.PRG'); [ "$1" = desk ] && auto=()
setsid $D/tools/sandbox --display 142 $W -- env SDL_AUDIODRIVER=dummy SDL_VIDEODRIVER=x11 /usr/bin/hatari --confirm-quit off \
  --tos $D/programs/st-cad-kidron/setup/emutos/emutos-512k-1.4/etos512us.img --machine st --memsize 4 --monitor mono --sound off --mousewarp off \
  --statusbar off --drive-led off --window --zoom 1 --borders off --frameskips 0 --fastfdc on \
  --printer $W/run/printer.out --harddrive $W/c "${auto[@]}" >$W/run/hatari.log 2>&1 &
echo $! > $W/run/hatari.pid
sleep 10
DISPLAY=:142 xdotool search --onlyvisible --class hatari 2>/dev/null | head -1 | while read w; do DISPLAY=:142 xdotool windowmove $w 0 0 windowfocus $w; done
rm -f $W/run/position-142
echo started
