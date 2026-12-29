#!/bin/bash
# hat.sh DRIVE EVENTS OUT.avi VBLS [PROGRAM]   one run of Hatari, fed by feed.so, recorded in the Atari's own time
D=~/oldcad-data; T=$(cd "$(dirname "$0")" && pwd); W=$(dirname "$T")
exec timeout ${LIMIT:-900} $D/tools/sandbox $W -- env FEED_EVENTS=$2 $FEEDX LD_PRELOAD=$T/feed.so SDL_AUDIODRIVER=dummy SDL_VIDEODRIVER=dummy /usr/bin/hatari --confirm-quit off \
 --tos $D/programs/st-cad-kidron/setup/emutos/emutos-512k-1.4/etos512us.img --machine st --memsize 4 --monitor ${MON:-mono} --sound off --mousewarp off \
 --statusbar off --drive-led off --window --zoom 1 --borders off --frameskips 0 --fast-forward on --fastfdc on --cpuclock ${CLOCK:-8} --run-vbls $4 \
 --avi-vcodec png --png-level 1 --avi-file $3 --avirecord --harddrive $1 --auto "${5:-C:\\CSCULPT.PRG}"
