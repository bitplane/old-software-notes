# the whole take; run in the box: tools/box timeout 590 bash .../take.sh
W=~/work/animasia-3d
bash $W/scripts/reset.sh
python3 -I $W/film/steps.py
for p in start p1 render p2 p3 p4; do echo "== $p"; bash $W/scripts/q.sh $W/film/$p.steps 280; done
# MAME is left stopped for a look; scripts/dn.sh ends it
