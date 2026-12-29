#!/bin/bash
# start.sh - from outside: tools/box bash .../programs/minidraft-atari/new/try/start.sh
# First run builds the C: drive and ROM in WORK, then starts Xvfb :126 and Hatari (ST, mono, EmuTOS 1.4) with MiniDraft, sandboxed.
# MD_WORK (default ~/work/minidraft-atari, as seen inside tools/box) and MD_DISPLAY (default 126) may be changed.
W=${MD_WORK:-$HOME/tmp/oc-try-minidraft-atari}
D=${MD_DISPLAY:-126}
S=${MD_SHOP:-$(cd "$(dirname "$(readlink -f "$0")")/../../../../.." && pwd)}
P=$S/programs/minidraft-atari/original
mkdir -p $W/hd/DRAWINGS $W/rom
[ -f $W/hd/MINIDRAF.PRG ] || cp $P/minidraf.prg $W/hd/MINIDRAF.PRG
[ -f $W/hd/MINIDRAF.RSC ] || cp $P/minidraf.rsc $W/hd/MINIDRAF.RSC
[ -f $W/rom/etos512us.img ] || cp $S/programs/st-cad-kidron/setup/emutos/emutos-512k-1.4/etos512us.img $W/rom/
. $S/shared/tools/hidden-display.sh
if ! xdpyinfo -display :$D >/dev/null 2>&1; then
  setsid Xvfb :$D -screen 0 1280x800x24 -nolisten tcp >$W/xvfb.log 2>&1 &
  echo $! >$W/xvfb.pid
fi
hidden_ready $D || exit 1
setsid $S/tools/sandbox --display $D $W -- hatari --confirm-quit off --tos $W/rom/etos512us.img \
  --machine st --memsize 4 --monitor mono --sound off --mousewarp off --statusbar off --drive-led off \
  --window --zoom 1 --borders off --frameskips 0 --fastfdc on --printer $W/printer.bin \
  --harddrive $W/hd --auto 'C:\MINIDRAF.PRG' >$W/hatari.log 2>&1 &
echo $! >$W/hatari.pid
sleep 8
win=$(DISPLAY=:$D xdotool search --onlyvisible --class hatari | head -1)
[ -n "$win" ] && DISPLAY=:$D xdotool windowmove $win 0 0 windowfocus $win
