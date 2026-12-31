#!/bin/bash
# tools/box bash start.sh [keep]   L'Architecte (ARCOS) in Hatari: mono ST, 4 MB, EmuTOS 1.4 (US), display 398.
# C: = <work>/disk (the floppy's files without DESK1.ACC, which hangs the start), A: = a copy of the image. ARCOS.PRG is auto-started.
# Needs <work>/disk.st (the .st from the original zip). "keep" leaves C: and A: as the last run left them (restart test).
# TOS=/path TRACE=1 MACHINE=... MEM=... override. Then: tools/box bash d.sh CMD...   Stop: tools/box bash stop.sh [all]
D=${OLDCAD:-~/oldcad-data}; W=${ARC_WORK:-$HOME/work/architecte-atari}; N=${ARC_DISPLAY:-398}
H=$(dirname "$(readlink -f "$0")")
mkdir -p $W/run/shots $W/disk
[ -f $W/disk.st ] || { unzip -p "$D/programs/architecte-atari/original/Architecte, L' (19xx)(-)(fr)[b].zip" >$W/disk.st; }
if [ "$1" != keep ] || [ ! -f $W/a.st ]; then cp $W/disk.st $W/a.st; fi
if [ ! -f $W/disk/ARCOS.PRG ]; then MTOOLS_SKIP_CHECK=1 mcopy -s -n -m -i $W/disk.st '::*' $W/disk/; [ -f $W/disk/DESK1.ACC ] && mv $W/disk/DESK1.ACC $W/run/DESK1.ACC.set-aside; fi
if ! DISPLAY=:$N xdpyinfo >/dev/null 2>&1; then
  setsid Xvfb :$N -screen 0 1280x800x24 -nolisten tcp >$W/run/xvfb.log 2>&1 & echo $! >$W/run/xvfb.pid; sleep 1
fi
TOS=${TOS:-$D/programs/st-cad-kidron/setup/emutos/emutos-512k-1.4/etos512us.img}
tr=(); [ -n "$TRACE" ] && tr=(--trace gemdos,xbios --trace-file $W/run/trace.log)
rm -f $W/run/cmd.fifo
setsid $D/tools/sandbox --display $N $W -- env SDL_AUDIODRIVER=dummy SDL_VIDEODRIVER=x11 /usr/bin/hatari --confirm-quit off \
  --tos $TOS --machine ${MACHINE:-st} --memsize ${MEM:-4} --monitor mono --sound off --mousewarp off --statusbar off --drive-led off \
  --window --zoom 1 --borders off --frameskips 0 --fastfdc on $([ -n "$NOFLOPPY" ] || echo --disk-a $W/a.st) --printer $W/run/printer.out \
  --cmd-fifo $W/run/cmd.fifo "${tr[@]}" --harddrive $W/disk --auto 'C:\ARCOS.PRG' >$W/run/hatari.log 2>&1 &
echo $! >$W/run/hatari.pid
sleep 9
DISPLAY=:$N xdotool search --onlyvisible --class hatari 2>/dev/null | head -1 | while read w; do DISPLAY=:$N xdotool windowmove $w 0 0 windowfocus $w; done
sleep 1
ARC_WORK=$W ARC_DISPLAY=$N python3 -I $H/drive.py home s:start
kill -STOP -- -$(cat $W/run/hatari.pid)
