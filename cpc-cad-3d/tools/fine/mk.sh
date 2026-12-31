# box: bash mk.sh NAME...   one fresh machine per drawing; script in draw/NAME.lua; result disk out/NAME.mfm
W=~/work/JOB; cd $W; mkdir -p out draw shots
for N in "$@"; do
  cp prog.mfm mame/run.mfm; rm -f mame/snap/*.png
  bash start.sh $W/mame/run.mfm; sleep 1.5
  { echo 'loadfile(B.."lib.lua","t",_ENV)() boot()'; cat draw/$N.lua; echo "sec(3) snap('$N.png')"; } > job.lua
  bash m.sh job.lua 160 >out/$N.log; echo "$N: $(grep -v "^tab\|^$" out/$N.log | tr "\n" " " | head -c 200)"
  echo 'M:exit()' > mame/cmd.tmp; mv mame/cmd.tmp mame/cmd.lua
  p=$(cat mame/mame.pid); for i in $(seq 100); do kill -0 $p 2>/dev/null || break; sleep .2; done
  kill $p 2>/dev/null
  cp mame/run.mfm out/$N.mfm; [ -f mame/snap/$N.png ] && cp mame/snap/$N.png shots/$N.png
done
rm -f mame/mame.pid
