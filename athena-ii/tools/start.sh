#!/bin/bash
# tools/box bash start.sh [desk]   Athena II 1.80 in Hatari (mono ST, 4 MB, EmuTOS 1.4) on a hidden display.
# C: = $W/c, made from the original zip on the first run (GDOS in C:\AUTO loads at boot). "desk" boots the GEM desktop.
# Settings: ATHENA_DISPLAY (default 171), ATHENA_WORK (default ~/tmp/oc-learn-athena-ii).
D=$(cd "$(dirname "$(readlink -f "$0")")/../../../../.." && pwd); W=${ATHENA_WORK:-$HOME/tmp/oc-learn-athena-ii}; n=${ATHENA_DISPLAY:-171}
mkdir -p $W/run/shots $W/unpack
if [ ! -f $W/c/ATHENAII.PRG ]; then
  ( cd $W/unpack && unzip -o -q $D/programs/athena-ii/original/athena_ii_1_80_iliad_software.zip && hmsa athena_ii_1_80_iliad_software.msa </dev/null &&
    mkdir -p $W/c && MTOOLS_SKIP_CHECK=1 mcopy -s -n -m -i athena_ii_1_80_iliad_software.st '::*' $W/c/ )
fi
if ! DISPLAY=:$n xdpyinfo >/dev/null 2>&1; then
  setsid Xvfb :$n -screen 0 1280x800x24 -nolisten tcp >$W/run/xvfb.log 2>&1 &
  echo $! > $W/run/xvfb.pid; sleep 1
fi
auto=(--auto 'C:\ATHENAII.PRG'); [ "$1" = desk ] && auto=()
rm -f $W/run/cmd.fifo
setsid $D/tools/sandbox --display $n $W -- env SDL_AUDIODRIVER=dummy SDL_VIDEODRIVER=x11 /usr/bin/hatari --confirm-quit off \
  --tos $D/programs/st-cad-kidron/setup/emutos/emutos-512k-1.4/etos512us.img --machine st --cpuclock 32 --memsize 4 --monitor mono --sound off --mousewarp off \
  --statusbar off --drive-led off --window --grab --zoom 1 --borders off --frameskips 0 --fastfdc on --conout 2 \
  --cmd-fifo $W/run/cmd.fifo --printer $W/run/printer.out --harddrive $W/c "${auto[@]}" >$W/run/hatari.log 2>&1 &
echo $! > $W/run/hatari.pid
sleep 10
DISPLAY=:$n xdotool search --onlyvisible --class hatari 2>/dev/null | head -1 | while read w; do DISPLAY=:$n xdotool windowmove $w 0 0 windowfocus $w; done
