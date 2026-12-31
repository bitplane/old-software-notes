# Work folder ~/work/cpc-vectoria-3d with scripts/ (these files), kit/ (cap32film), cpm.dsk, master.dsk (copy of the program disc).
# tools/box timeout 600 bash ~/work/cpc-vectoria-3d/scripts/run.sh TAKE [disk] : play out/TAKE/steps.txt headless, no speed limit
W=~/work/cpc-vectoria-3d; T=$W/out/$1; mkdir -p $T/snap; cp $W/cpm.dsk $T/; cp ${2:-$W/master.dsk} $T/vec.dsk
sed "s|__SHARE_PATH__|$W/kit|g" $W/kit/cap32.cfg.tmpl > $T/cap32.cfg
${SANDBOX:?set it to the workshop tools/sandbox} $W -- env FILM=$T SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy timeout ${LIMIT:-560} $W/kit/cap32film -c $T/cap32.cfg \
  -O system.model=2 -O system.limit_speed=0 -O video.scr_fps=0 -O video.scr_led=0 -O sound.enabled=0 -O video.scr_scale=2 -O video.scr_style=0 $PRN $T/cpm.dsk > $T/cap32.log 2>&1
tail -1 $T/events.log | head -c 100; grep -c saved $T/cap32.log
