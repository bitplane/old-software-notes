#!/usr/bin/env bash
# Run in the box:  tools/box bash ~/work/gfa-draft-plus-15e/scripts/start.sh
# Needs start.sh, drive.py, d.sh and quit.sh in WORK/scripts (copies are in programs/gfa-draft-plus-15e/new/try).
# Starts Xvfb :123 and Hatari (in the sandbox, no network) running GFA Draft Plus from WORK/st as drive C.
# "start.sh desktop" leaves you at the EmuTOS desktop instead.
set -eu
shop=${SHOP:-$PWD}    # the workshop folder; run from its root
W=${W:-$HOME/work/gfa-draft-plus-15e}
rom=$shop/shared/emutos/original/emutos/x/emutos-1024k-1.3/etos1024k.img
source $shop/shared/tools/hidden-display.sh
if [ ! -f $W/st/DRAFTPLS.PRG ]; then    # copy the disk's files into the folder that becomes drive C
    mkdir -p $W/unpack $W/st
    unzip -o -q $shop/programs/gfa-draft-plus-15e/original/gfa_draft_plus_glentop_press.zip -d $W/unpack
    MTOOLS_SKIP_CHECK=1 mcopy -s -n -m -i $W/unpack/gfa_draft_plus_glentop_press.ST '::*' $W/st/
fi
if ! xdpyinfo -display :123 >/dev/null 2>&1; then
    setsid Xvfb :123 -screen 0 640x400x24 -nolisten tcp -extension GLX > $W/xvfb.log 2>&1 &
    echo $! > $W/xvfb.pid
    hidden_ready 123
fi
auto=(--auto 'C:\DRAFTPLS.PRG'); [ "${1-}" = desktop ] && auto=()
rm -f $W/hatari.fifo
touch $W/hatari.cfg
setsid $shop/tools/sandbox --display 123 $W -- hatari --configfile $W/hatari.cfg --tos $rom \
    --machine st --memsize 4 --monitor mono --sound off --confirm-quit off \
    --fullscreen --zoom 1 --statusbar off --drive-led off --mousewarp off --fastfdc on \
    --printer $W/printer.out --rs232-in /dev/null --rs232-out $W/plotter.out \
    --cmd-fifo $W/hatari.fifo --harddrive $W/st "${auto[@]}" > $W/hatari.log 2>&1 &
echo $! > $W/sandbox.pid
sleep 27    # EmuTOS boot, then the program's file selector
import -display :123 -window root $W/start.png
