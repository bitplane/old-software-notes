#!/bin/bash
# Run inside tools/box:  tools/box bash start.sh [desktop]   (settings: W = work folder, N = display, EXTRA = more Hatari options, e.g. "--cpuclock 32" to compute faster)
# GeoCAD 1.0 on Hatari (Atari ST, 4 MB, mono 640x400, EmuTOS 1.3). C: = WORK/st, program in C:\GEOCAD.
set -eu
shop=~/oldcad-data; W=${W:-$HOME/work/geocad-atari}; N=${N:-127}
rom=$shop/shared/emutos/original/emutos/x/emutos-1024k-1.3/etos1024k.img
source $shop/shared/tools/hidden-display.sh
mkdir -p $W/shots $W/home $W/st; cd $W; touch home/hatari.cfg
if [ ! -d st/GEOCAD ]; then   # first run: unpack the original, and set the search paths
    mkdir -p unpack; unzip -q -o $shop/programs/geocad-atari/original/CCE_1097.ZIP -d unpack || true
    chmod -R u+rwX unpack; cp -r unpack/CCE_1097.PD/GEOCAD st/GEOCAD
    here=$(dirname "$(readlink -f "$0")"); if [ -f "$here/GEOCAD.INF" ]; then cp "$here/GEOCAD.INF" st/GEOCAD/GEOCAD.INF; fi
fi
if ! xdpyinfo -display :$N >/dev/null 2>&1; then
    setsid Xvfb :$N -screen 0 640x400x24 -nolisten tcp > xvfb.log 2>&1 < /dev/null &
    echo $! > xvfb.pid
fi
hidden_ready $N
rm -f "$W/hatari.fifo"
auto=(--auto 'C:\GEOCAD\GEO.PRG'); [ "${1-}" = desktop ] && auto=()
setsid $shop/tools/sandbox --display $N $W -- hatari --configfile $W/home/hatari.cfg --tos $rom \
    --machine st --memsize 4 --monitor mono --sound off --confirm-quit off --fullscreen --zoom 1 \
    --statusbar off --drive-led off --mousewarp off --fastfdc on --printer $W/printer.out \
    --cmd-fifo $W/hatari.fifo --harddrive $W/st ${EXTRA-} "${auto[@]}" > hatari.log 2>&1 < /dev/null &
echo $! > hatari.pid
