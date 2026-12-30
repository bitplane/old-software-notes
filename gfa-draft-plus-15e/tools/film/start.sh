#!/bin/bash
# start.sh WORK TAKE [hatari options] (in the box): Hatari with GFA Draft Plus 1.5E on hidden display :333, recording TAKE.avi
set -eu
W=$1; TAKE=$2; shift 2
S=${OLDCAD:?set OLDCAD to the workshop root}
. $S/shared/tools/hidden-display.sh
if [ ! -f $W/st/DRAFTPLS.PRG ]; then
  mkdir -p $W/unpack $W/st
  unzip -o -q $S/programs/gfa-draft-plus-15e/original/gfa_draft_plus_glentop_press.zip -d $W/unpack
  MTOOLS_SKIP_CHECK=1 mcopy -s -n -m -i $W/unpack/gfa_draft_plus_glentop_press.ST '::*' $W/st/
fi
if ! xdpyinfo -display :333 >/dev/null 2>&1; then
  setsid Xvfb :333 -screen 0 1280x800x24 -nolisten tcp >$W/xvfb.log 2>&1 &
  echo $! >$W/xvfb.pid; hidden_ready 333
fi
rm -f $W/takes/$TAKE.avi $W/hatari.fifo; touch $W/hatari.cfg
setsid timeout 6000 $S/tools/sandbox --display 333 $W -- hatari --configfile $W/hatari.cfg --confirm-quit off \
  --tos $S/shared/emutos/original/emutos/x/emutos-1024k-1.3/etos1024k.img --machine st --memsize 4 --monitor mono --sound off \
  --mousewarp off --statusbar off --drive-led off --window --zoom 1 --borders off --frameskips 0 --fastfdc on \
  --printer $W/printer.out --cmd-fifo $W/hatari.fifo --rs232-in /dev/null --rs232-out $W/plotter.out \
  --avirecord --avi-vcodec png --png-level 1 --avi-file $W/takes/$TAKE.avi "$@" \
  --harddrive $W/st --auto 'C:\DRAFTPLS.PRG' >$W/hatari.log 2>&1 &
echo $! >$W/hatari.pid
for i in $(seq 60); do win=$(DISPLAY=:333 xdotool search --onlyvisible --class hatari 2>/dev/null | head -1); [ -n "$win" ] && break; sleep .5; done
DISPLAY=:333 xdotool windowmove $win 0 0 windowfocus $win; DISPLAY=:333 xset m 1/1 0; DISPLAY=:333 xdotool mousemove 320 200; sleep 1; echo 'hatari-shortcut mousegrab' >$W/hatari.fifo; echo started
