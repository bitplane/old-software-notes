cd ~/work/perspektive-pd-atari
./take.sh take3 shift > take3.log 2>&1
cp run/HENSV.PER c/V.PER; ./x.sh k:Control_L+l w:3 c:300,119 t:V.PER k:Return w:5 c:300,350 w:1 k:Control_L+h w:8 't:<' w:6 't:<' w:6 't:<' w:6 m:20,390 s:inset; rm c/V.PER; echo ok > next.done
