#!/bin/bash
# spin.sh - the turning solid: first the part with both holes in the middle, seen from outside, then the finished one, half a turn and a quarter
cd ~/tmp/kompas-learn; export DISPLAY=:601 PATH=$PWD/film:$PWD/tools:$PATH
op() { m k:ctrl+o w:2 d:460,527 w:0.4 "t:$1" w:0.3 k:Return w:3; maxdoc >/dev/null; m 151,60 w:0.6 200,506 w:1.2 d:470,85 w:0.2 t:1 k:Return w:1 613,85 w:0.8 596,470 w:0.6 m:628,690 w:0.8; }
turn() { local a=$(date +%s.%N); STEP=$1 python3 orbit.py $2 $3 $4 $5; echo "[$a, $(date +%s.%N), \"$1\", \"turn\"]" >> $EVLOG; }
export STEP=empty0; m k:ctrl+n w:1.5 d:438,305 w:2.5; maxdoc >/dev/null; m 151,60 w:0.6 200,550 w:1
export STEP=empty; m m:628,560 w:2; shot y-empty 1026x792+0+0
export STEP=open1; op 'C:\shoe1\corner-shoe.m3d'; turn a2 90 180 .6 .05
export STEP=hold1; m m:940,640 w:1.5 k:Escape w:0.6; shot y-outside 1026x792+0+0
export STEP=open2; op 'C:\shoe\corner-shoe.m3d'; turn k1 90 180 .5 .06
export STEP=hold2; m w:2; turn k3 270 90 .5 .06; export STEP=hold3; m m:940,640 w:2; shot y-quarter 1026x792+0+0
