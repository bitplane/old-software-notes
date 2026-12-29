#!/bin/bash
# fresh.sh [high|med|low] - (re)starts Hatari on :201 (in the box) with drive/ as C:, ST CAD autostarted
D=~/work/st-cad-kidron-data; W=~/oldcad-data; cd $D
[ -s k/hatari.pid ] && { kill $(cat k/hatari.pid) 2>/dev/null; sleep 2; }
if ! xdpyinfo -display :201 >/dev/null 2>&1; then
  setsid Xvfb :201 -screen 0 1400x1000x24 > k/xvfb.log 2>&1 < /dev/null & echo $! > k/xvfb.pid; sleep 2
fi
A=(--monitor mono); [ "$1" = med ] && A=(--monitor rgb --tos-res med); [ "$1" = low ] && A=(--monitor rgb --tos-res low)
setsid $W/tools/sandbox --display 201 $D -- env SDL_VIDEODRIVER=x11 SDL_AUDIODRIVER=dummy hatari --confirm-quit off \
  --tos $D/emutos/emutos-512k-1.4/etos512${ROM:-us}.img --machine ste --memsize 1 --cpuclock 8 --cpulevel 0 "${A[@]}" --sound off --mousewarp off \
  --statusbar off --drive-led off --window --zoom 1 --borders off --frameskips 0 --fast-forward off --fastfdc on --harddrive $D/drive \
  --auto 'C:\STCAD\ST_CAD.PRG' > k/hatari.log 2>&1 < /dev/null & echo $! > k/hatari.pid
export DISPLAY=:201
for i in $(seq 40); do w=$(xdotool search --onlyvisible --name Hatari 2>/dev/null | head -1); [ -n "$w" ] && break; sleep .25; done
[ -n "$w" ] && { xdotool windowmove $w 0 0; xdotool windowfocus $w; } || echo no window
sleep 12
