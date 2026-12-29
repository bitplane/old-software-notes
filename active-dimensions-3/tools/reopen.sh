# start the 3D editor afresh and open each of our files, one screenshot each (revolved ones tilted)
. "$(dirname "$0")/env.sh"
A="bash $W/tools/act.sh"
bash $W/tools/run.sh Ad3cad; sleep 7; $A c:300,250 s:1
open(){ $A k:ctrl+n s:.4 k:n s:.4 k:ctrl+o s:.8 "t:D:\\$1.ad3" k:Return s:1.2; }
for f in triangle triangle-apex square square-corner tall-triangle hexagon dodecagon; do open $f; $A shot:r-$f; done
for f in cylinder frustum cone cone-low; do open $f; $A c:15,260 d:175,250,180,285 s:.8 shot:r-$f; done
open square; $A c:175,250 c:15,260 d:175,250,215,225 s:.8 shot:ex0
