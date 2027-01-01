#!/usr/bin/env bash
# start.sh [DRIVEDIR]: Xvfb :518 and Hatari running GFADRAFT.PRG from WORK/st. Run in the box from the workshop root.
set -eu
shop=$PWD          # run from the workshop root
W=~/work/gfa-draft
rom=$shop/shared/emutos/original/emutos/x/emutos-1024k-1.3/etos1024k.img
source $shop/shared/tools/hidden-display.sh
if ! xdpyinfo -display :518 >/dev/null 2>&1; then
    setsid Xvfb :518 -screen 0 640x400x24 -nolisten tcp -extension GLX > $W/xvfb.log 2>&1 &
    echo $! > $W/xvfb.pid
    hidden_ready 518
fi
rm -f $W/hatari.fifo; touch $W/hatari.cfg
setsid $shop/tools/sandbox --display 518 $W -- hatari --configfile $W/hatari.cfg --tos $rom \
    --machine st --memsize 4 --monitor mono --sound off --confirm-quit off \
    --fullscreen --zoom 1 --statusbar off --drive-led off --mousewarp off --fastfdc on \
    --printer $W/printer.out --rs232-in /dev/null --rs232-out $W/plotter.out \
    --cmd-fifo $W/hatari.fifo --harddrive $W/st --auto 'C:\GFADRAFT\GFADRAFT.PRG' > $W/hatari.log 2>&1 &
echo $! > $W/sandbox.pid
