# box: bash op.sh NAME...  : fresh machine, load the saved body from out/NAME.mfm, pictures in op/NAME.*.png, log op/NAME.log
W=~/work/JOB; cd $W
for N in "$@"; do
  cp out/$N.mfm mame/run.mfm; rm -f mame/snap/*.png
  bash start.sh $W/mame/run.mfm; sleep 1.5
  { echo 'loadfile(B.."lib.lua","t",_ENV)() boot()'; cat open/$N.lua; } > job.lua
  bash m.sh job.lua 160 >op/$N.log; echo "$N: $(grep -v '^ram\|^angle' op/$N.log | tr '\n' ' ')"
  p=$(cat mame/mame.pid); kill $p 2>/dev/null; for i in $(seq 50); do kill -0 $p 2>/dev/null || break; sleep .2; done
  for s in mame/snap/*.png; do [ -f "$s" ] && cp "$s" op/$N.$(basename "$s"); done
done
rm -f mame/mame.pid
