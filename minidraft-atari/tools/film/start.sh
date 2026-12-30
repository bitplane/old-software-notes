#!/bin/bash
# start.sh WORK DISPLAY [take.avi]  (run inside the box) - fresh C: drive, Xvfb and Hatari with MiniDraft; AVI if a file is named
set -eu
W=$1; D=$2; AVI=${3:-}
S=${OLDCAD_DATA:?set it to the workshop folder}
P=$S/programs/minidraft-atari/original
. $S/shared/tools/hidden-display.sh
mkdir -p $W/hd/DRAWINGS $W/rom
cp $P/minidraf.prg $W/hd/MINIDRAF.PRG
cp $P/minidraf.rsc $W/hd/MINIDRAF.RSC
[ -f $W/rom/etos512us.img ] || cp $S/programs/st-cad-kidron/setup/emutos/emutos-512k-1.4/etos512us.img $W/rom/
if ! xdpyinfo -display :$D >/dev/null 2>&1; then
  setsid Xvfb :$D -screen 0 1280x800x24 -nolisten tcp >$W/xvfb.log 2>&1 &
  echo $! >$W/xvfb.pid
fi
hidden_ready $D
rec=()
[ -n "$AVI" ] && { rec=(--avirecord --avi-vcodec png --png-level 1 --avi-file "$AVI"); }
setsid timeout 5000 $S/tools/sandbox --display $D $W -- hatari --confirm-quit off --tos $W/rom/etos512us.img \
  --machine st --memsize 4 --monitor mono --sound off --mousewarp off --statusbar off --drive-led off \
  --window --zoom 1 --borders off --frameskips 0 --fastfdc on --printer $W/printer.bin \
  "${rec[@]}" --harddrive $W/hd --auto 'C:\MINIDRAF.PRG' >$W/hatari.log 2>&1 &
echo $! >$W/hatari.pid
sleep 9
win=$(DISPLAY=:$D xdotool search --onlyvisible --class hatari | head -1)
[ -n "$win" ] && DISPLAY=:$D xdotool windowmove $win 0 0 windowfocus $win
echo started
