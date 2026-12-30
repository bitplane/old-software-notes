#!/bin/bash
# tools/box bash start.sh mono|color [avi-name]   Hatari with CAD-3D 2.02 on hidden display :305
D=~/oldcad-data; W=${FILM_WORK:?set it to the work folder}
mode=${1:-color}
if ! DISPLAY=:305 xdpyinfo >/dev/null 2>&1; then
  setsid Xvfb :305 -screen 0 1280x800x24 -nolisten tcp >$W/run/xvfb.log 2>&1 &
  echo $! > $W/run/xvfb.pid; sleep 1
fi
mon=(--monitor mono); [ $mode = color ] && mon=(--monitor rgb --tos-res med)
avi=(); [ -n "$2" ] && avi=(--avirecord --avi-vcodec png --png-level 1 --avi-file $W/run/$2.avi)
setsid $D/tools/sandbox --display 305 $W -- env SDL_AUDIODRIVER=dummy SDL_VIDEODRIVER=x11 timeout 3000 /usr/bin/hatari --confirm-quit off \
  --tos $D/programs/st-cad-kidron/setup/emutos/emutos-512k-1.4/etos512us.img --machine st --memsize 4 --cpuclock ${CLK:-32} "${mon[@]}" --sound off --mousewarp off \
  --statusbar off --drive-led off --window --zoom 1 --borders off --frameskips 0 --fastfdc on \
  --harddrive $W/c "${avi[@]}" --auto 'C:\CAD3D2.PRG' >$W/run/hatari.log 2>&1 &
echo $! > $W/run/hatari.pid
sleep 9
DISPLAY=:305 xdotool search --onlyvisible --class hatari 2>/dev/null | head -1 | while read w; do DISPLAY=:305 xdotool windowmove $w 0 0 windowfocus $w; done
