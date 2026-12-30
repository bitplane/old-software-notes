#!/usr/bin/env bash
# Run inside the box: session.sh [MEMSTATE]. Hidden display 330 and Hatari with Drafix, video in emulated time to takes/live.avi.
set -euo pipefail
W=~/work/drafix-atari
D=$(cd "$(dirname "$0")/../../../../.." && pwd)
cd $W; mkdir -p fb
[[ -e /tmp/.X11-unix/X330 || -e /tmp/.X330-lock ]] && { echo "display taken"; exit 1; }
source $D/shared/tools/hidden-display.sh
setsid Xvfb :330 -fbdir $W/fb -screen 0 640x400x24 -nolisten tcp -extension GLX > xvfb.log 2>&1 &
echo $! > xvfb.pid
hidden_ready 330
rt=$D/shared/screening/cad-screen-3/root
[[ -p hatari.fifo ]] && rm -f $W/hatari.fifo
printf '[Memory]\nszMemoryCaptureFileName = %s/state.sav\n[Log]\nbConfirmQuit = FALSE\n' $W > hatari.cfg
extra=(--auto "${AUTO:-C:\\DFX.PRG}"); [[ -n ${1:-} ]] && { cp "$1" $W/state.sav; extra=(--memstate $W/state.sav); }
export LD_LIBRARY_PATH=$rt/usr/lib/x86_64-linux-gnu
setsid $D/tools/sandbox --display 330 $W -- $rt/usr/bin/hatari --configfile $W/hatari.cfg \
  --tos $D/shared/emutos/original/emutos/x/emutos-1024k-1.3/etos1024k.img \
  --machine st --cpuclock 32 --compatible off --memsize 4 --monitor mono --sound off --confirm-quit off \
  --fullscreen --zoom 1 --statusbar off --drive-led off --mousewarp off --fastfdc on \
  --avi-vcodec png --png-level 3 --avi-file $W/takes/live.avi \
  --printer $W/printer.out --rs232-in /dev/null --rs232-out $W/plotter.out \
  --cmd-fifo $W/hatari.fifo --harddrive $W/st "${extra[@]}" > hatari.log 2>&1 &
echo $! > hatari.pid
