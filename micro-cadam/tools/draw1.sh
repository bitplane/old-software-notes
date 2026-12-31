# draw1.sh: boot, log on as CAD,DEMO, start SAVETEST,1, draw a line, a box and a circle, file it (run in tools/box)
W=${MCW:-$HOME/work/micro-cadam}; T=$(dirname "$(readlink -f "$0")"); Q="python3 -I $T/q.py"
$Q quit; sleep 1
$Q start s:22 t:MCADAM s:30 y:CAD,DEMO s:1 k:ret s:8 at:33,438 c s:2 t:SAVETEST,1 s:6 at:320,240 k:f1 s:2 at:344,119 c s:3 at:340,435 c s:3 shot:o1
$Q t:-2,-1 s:2 t:2,-1 s:2 t:-1,0 s:2 t:1,0 s:2 t:1,0 s:2 t:1,1 s:2 t:1,1 s:2 t:-1,1 s:2 t:-1,1 s:2 t:-1,0 s:3 shot:o2
$Q at:320,240 k:f1 s:2 at:367,119 c s:3 t:3,1,0.5 s:4 at:320,240 k:f1 s:2 at:295,215 c s:3 at:151,435 c s:8 shot:o3 k:ret s:8 shot:saved
