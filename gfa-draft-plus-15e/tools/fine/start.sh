#!/usr/bin/env bash
# start.sh [DRIVEDIR]: Xvfb :468 and Hatari running DRAFTPLS.PRG from WORK/st. Run in the box from the workshop root.
set -eu
shop=$PWD
W=~/work/gfa-draft-plus-15e
rom=$shop/shared/emutos/original/emutos/x/emutos-1024k-1.3/etos1024k.img
source $shop/shared/tools/hidden-display.sh
if [ ! -f $W/st/DRAFTPLS.PRG ]; then
    MTOOLS_SKIP_CHECK=1 mcopy -s -n -m -i $W/unpack/gfa_draft_plus_glentop_press.ST '::*' $W/st/
fi
if ! xdpyinfo -display :468 >/dev/null 2>&1; then
    setsid Xvfb :468 -screen 0 640x400x24 -nolisten tcp -extension GLX > $W/xvfb.log 2>&1 &
    echo $! > $W/xvfb.pid
    hidden_ready 468
fi
rm -f $W/hatari.fifo; touch $W/hatari.cfg
setsid $shop/tools/sandbox --display 468 $W -- hatari --configfile $W/hatari.cfg --tos $rom \
    --machine st --memsize 4 --monitor mono --sound off --confirm-quit off \
    --fullscreen --zoom 1 --statusbar off --drive-led off --mousewarp off --fastfdc on \
    --printer $W/printer.out --rs232-in /dev/null --rs232-out $W/plotter.out \
    --cmd-fifo $W/hatari.fifo --harddrive $W/st --auto 'C:\DRAFTPLS.PRG' > $W/hatari.log 2>&1 &
echo $! > $W/sandbox.pid
