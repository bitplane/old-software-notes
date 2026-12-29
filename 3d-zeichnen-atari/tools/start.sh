#!/bin/bash
# tools/box bash start.sh   3D-Zeichnen: Hatari (mono ST, 4 MB, EmuTOS 1.4 US), C: = a host folder, display :144.
# C:\ must hold GFABASRO.PRG, ZEICHNEN.BAS, HARDCOPY.PRG and the folders CRD and PO (the paths are fixed at the root).
# GFABASRO starts by itself; choose ZEICHNEN.BAS in its file box.
D=${WORKSHOP:-~/oldcad-data}; W=${WORK:-$HOME/tmp/oc-learn-3d-zeichnen-atari}
mkdir -p $W/run/shots
if [ ! -f $W/c/ZEICHNEN.BAS ]; then
  mkdir -p $W/c/CRD $W/c/PO; O=$D/programs/3d-zeichnen-atari/original
  for f in $O/*.prg $O/*.bas $O/*.doc; do n=${f##*/}; cp $f $W/c/${n^^}; done
  for d in crd po; do for f in $O/$d/*; do n=${f##*/}; cp $f $W/c/${d^^}/${n^^}; done; done
  chmod -R u+w $W/c
fi
if ! DISPLAY=:144 xdpyinfo >/dev/null 2>&1; then
  setsid Xvfb :144 -screen 0 1280x800x24 -nolisten tcp >$W/run/xvfb.log 2>&1 &
  echo $! > $W/run/xvfb.pid; sleep 1
fi
setsid $D/tools/sandbox --display 144 $W -- env SDL_AUDIODRIVER=dummy SDL_VIDEODRIVER=x11 /usr/bin/hatari --confirm-quit off \
  --tos $D/programs/st-cad-kidron/setup/emutos/emutos-512k-1.4/etos512us.img --machine st --memsize 4 --monitor mono --sound off --mousewarp off \
  --statusbar off --drive-led off --window --zoom 1 --borders off --frameskips 0 --fastfdc on \
  --harddrive $W/c --auto 'C:\GFABASRO.PRG' >$W/run/hatari.log 2>&1 &
echo $! > $W/run/hatari.pid
sleep 10
DISPLAY=:144 xdotool search --onlyvisible --class hatari 2>/dev/null | head -1 | while read w; do DISPLAY=:144 xdotool windowmove $w 0 0 windowfocus $w; done
