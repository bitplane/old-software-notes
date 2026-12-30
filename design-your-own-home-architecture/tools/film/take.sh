# records the whole take; run in the box: tools/box timeout 500 bash .../take.sh
W=~/work/design-your-own-home-architecture
bash $W/scripts/dn.sh >/dev/null; cp $W/run/arch.orig $W/run/arch.2mg; bash $W/scripts/up.sh >/dev/null
bash $W/scripts/q.sh $W/film/boot.steps 150
python3 -I $W/film/steps.py film && for p in p1 p2 p3 p3b p4; do bash $W/scripts/q.sh $W/film/$p.steps 300; done
bash $W/scripts/dn.sh >/dev/null
