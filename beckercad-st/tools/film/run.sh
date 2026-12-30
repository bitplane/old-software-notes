#!/usr/bin/env bash
# run.sh : start Xvfb :294 and BeckerCAD ST US-1.29 in Hatari (in the box). Stays in the foreground.
set -u
W=${FILM_WORK:?set FILM_WORK to the work folder}
S=${OLDCAD_DATA:?set OLDCAD_DATA to the workshop root}
B=$S/programs/cad-3d/setup
. $S/shared/tools/hidden-display.sh
[ -e /tmp/.X11-unix/X294 ] && { echo "display 294 in use"; exit 1; }
Xvfb :294 -screen 0 800x600x24 -nolisten tcp >$W/xvfb.log 2>&1 &
XP=$!; echo $XP > $W/xvfb.pid
hidden_ready 294 || exit 1
rm -f $W/hatari.fifo
export LD_LIBRARY_PATH=$B/root/usr/lib/x86_64-linux-gnu
DISPLAY=:294 timeout ${LIMIT:-9000} $S/tools/sandbox --display 294 $W -- $B/root/usr/bin/hatari \
  --tos $B/emutos/emutos-512k-1.4/etos512us.img --machine st --cpuclock 32 --memsize 4 --monitor mono --sound off --fastfdc on \
  --statusbar off --drive-led off --borders off --zoom 1 --confirm-quit off --mousewarp off \
  --disk-a $W/guest/disks/beckercad_us_1_29_abacus_software_system_disk.st --disk-b $W/guest/v129/drawings.st \
  --protect-floppy auto --harddrive $W/guest/v129/c --cmd-fifo $W/hatari.fifo --avi-vcodec png --png-level 1 \
  --auto 'C:\BCAD.PRG' >$W/hatari.log 2>&1
kill $XP
