#!/bin/bash
# tools/box bash start.sh [PRG]   DynaCADD 2.04 in Hatari (mono ST, 4 MB, EmuTOS 1.4) on hidden display :324.
# C: = $W/c, made on the first run from DYNACADD.zip (DCDISK1-4 copied into C:\DYNACADD). PRG is the Atari path to autostart; default the ST program; "desk" boots the GEM desktop.
D=$HOME/oldcad-data; W=~/work/dynacadd-atari
mkdir -p $W/run/shots $W/unpack
if [ ! -f $W/c/DYNACADD/DCAD3STF.PRG ]; then
  python3 -I -c 'import sys,zipfile; zipfile.ZipFile(sys.argv[1]).extractall(sys.argv[2])' $D/programs/dynacadd-atari/original/DYNACADD.zip $W/unpack/fan &&
    mkdir -p $W/c/DYNACADD && for i in 1 2 3 4; do cp -r $W/unpack/fan/DCDISK$i/. $W/c/DYNACADD/; done
fi
if ! DISPLAY=:324 xdpyinfo >/dev/null 2>&1; then
  setsid Xvfb :324 -screen 0 1280x800x24 -nolisten tcp >$W/run/xvfb.log 2>&1 &
  echo $! > $W/run/xvfb.pid; sleep 1
fi
auto=(--auto "${1:-C:\\DYNACADD\\DCAD3STF.PRG}"); [ "$1" = desk ] && auto=()
REC=(); [ -n "$AVI" ] && REC=(--avirecord --avi-vcodec png --png-level 1 --avi-fps 71 --avi-file $W/run/$AVI)
setsid $D/tools/sandbox --display 324 $W -- env SDL_AUDIODRIVER=dummy SDL_VIDEODRIVER=x11 /usr/bin/hatari --confirm-quit off \
  --tos $D/programs/st-cad-kidron/setup/emutos/emutos-512k-1.4/etos512us.img --machine st --memsize 4 --monitor mono --sound off --mousewarp off \
  --statusbar off --drive-led off --window --zoom 1 --borders off --frameskips 3 --fast-forward on --fastfdc on \
  "${REC[@]}" --printer $W/run/printer.out --harddrive $W/c "${auto[@]}" >$W/run/hatari.log 2>&1 &
echo $! > $W/run/hatari.pid
sleep 14
DISPLAY=:324 xdotool search --onlyvisible --class hatari 2>/dev/null | head -1 | while read w; do DISPLAY=:324 xdotool windowmove $w 0 0 windowfocus $w; done
DISPLAY=:324 import -window root -crop 640x400+0+0 +repage $W/run/shots/start.png
