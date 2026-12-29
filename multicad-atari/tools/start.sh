#!/bin/bash
# MultiCAD 1.30 on Hatari. Run from the workshop:  tools/box bash programs/multicad-atari/new/notes/tools/start.sh
# Work folder ~/work/multicad-atari (in the box: ~/work/multicad-atari). Display 125, or set D.
HERE=$(dirname "$(readlink -f "$0")"); SHOP=${SHOP:-$(readlink -f "$HERE/../../../../..")}
W=${W:-$HOME/work/multicad-atari}; D=${D:-125}
export DISPLAY=:$D
. $SHOP/shared/tools/hidden-display.sh
mkdir -p "$W"; cd "$W" || exit 1
# The disk has no usable boot sector for mtools, so fat.py unpacks it.
[ -f st/MULTICPD.PRG ] || python3 -I "$HERE/fat.py" "$SHOP/programs/multicad-atari/original/Floppyshop Art 4642 (19xx)(Floppyshop).st" "$W/st" >unpack.log
if ! xdpyinfo >/dev/null 2>&1; then
  setsid Xvfb :$D -screen 0 640x400x24 -nolisten tcp -extension GLX >xvfb.log 2>&1 &
  echo $! > xvfb.pid; hidden_ready $D || exit 1
fi
rm -f hatari.fifo; touch hatari.cfg
setsid $SHOP/tools/sandbox --display $D "$W" -- hatari --configfile "$W/hatari.cfg" \
  --tos $SHOP/shared/emutos/original/emutos/x/emutos-1024k-1.3/etos1024k.img \
  --machine st --memsize 4 --monitor mono --sound off --confirm-quit off \
  --fullscreen --zoom 1 --statusbar off --drive-led off --mousewarp off --fastfdc on \
  --printer "$W/printer.out" --rs232-in /dev/null --rs232-out "$W/plotter.out" \
  --cmd-fifo "$W/hatari.fifo" --harddrive "$W/st" --auto 'C:\MULTICPD.PRG' >hatari.log 2>&1 &
echo $! > hatari.pid
sleep 12
import -window root shot.png
