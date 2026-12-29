#!/bin/bash
# tools/box bash run.sh TAKE : play TAKE/steps.txt in the patched Caprice32, no speed limit; changed screens go to TAKE/f/FRAME.png
W=~/work/cpc-vectoria-3d; T=$W/$1; mkdir -p $T/snap $T/f; cp $W/cpm.dsk $T/; cp ${DATA:-$W/master.dsk} $T/vec.dsk
sed "s|__SHARE_PATH__|$W/kit|g" $W/kit/cap32.cfg.tmpl > $T/cap32.cfg
~/oldcad-data/tools/sandbox $W -- env FILM=$T SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy timeout ${LIMIT:-560} $W/kit/cap32film -c $T/cap32.cfg \
  -O system.model=2 -O system.limit_speed=0 -O video.scr_fps=0 -O video.scr_led=0 -O sound.enabled=0 -O video.scr_scale=2 -O video.scr_style=0 $T/cpm.dsk > $T/cap32.log 2>&1
tail -2 $T/events.log; ls $T/f | wc -l; grep -i saved $T/cap32.log | tail -2
