#!/bin/bash
# scoop.sh - on the other computer: the practice piece from nothing, with the time of each step
cd ~/tmp/surfcam-learn; export PATH=$PWD/tools:$PATH DISPLAY=:351; T0=$(date +%s%N); t() { T1=$(date +%s%N); echo "$(( (T1-T0)/100000000 )) tenths: $1"; T0=$T1; }
arc() { m g:ca k:r w:.4 t:$1 k:Tab t:$2 k:Tab t:$3 k:Return w:.4 P:$4 w:.3 k:Escape; }
cir() { m g:cc k:r w:.3 t:$1 k:Return w:.3 P:$2 k:Escape; }
m k:Escape new view:7 cview:5 col:11; t "new, view, plane, colour"
arc .5 180 360 1,0,1; t "first arc"; arc 1.3 180 360 3,0,1.3; arc 1.6 190 350 6,0,1.8; m g:df w:.4; t "two more arcs, fit"
m g:cuc w:.4 k:s w:.5 k:v w:.4 k:d w:1.2 k:Return w:1 k:Escape; t "surface through the arcs"
m save:scoopb2; t "save"
m new view:2 cview:5 col:14 g:csnp w:.4 450,195 w:.4 510,195 w:.3 k:Return w:.4 P:1,0,1 P:-1,0,1.4 P:-4,0,1.2 k:d w:.4 k:Escape; t "handle's path"
cir .35 1,0,1; cir .5 -1,0,1.4; cir .3 -4,0,1.2; m g:df w:.5; t "three circles, fit"
m k:Escape g:cud w:.5 k:s w:.4 780,422 w:.5 1000,527 w:.5 k:c w:.4 1000,527 w:.5 655,340 w:.5 k:c w:.4 655,340 w:.5 137,410 w:.5 k:c w:.4 137,410 w:.5 k:d w:1; t "sweep"
m k:Escape g:fa w:1 't:c:\work\scoopb2.dem' k:Return w:1 k:Return w:.4 k:Escape view:7 g:df w:.4; t "append the bowl, view, fit"
m g:dso w:.4 387,154 w:.4 423,173 w:.4 387,174 w:.4 423,193 w:.3 k:Return w:.4 k:Escape g:dsvd w:1 k:h w:2; t "shade options, shade"
