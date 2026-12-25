#!/bin/bash
# reopen.sh - after a restart, opens every kept file in the program and takes its picture (fits it to the window first)
cd ~/tmp/kompas-learn; export DISPLAY=:601 PATH=$PWD/film:$PWD/tools:$PATH; X=~/tmp/cad-screen-2/boxes/kompas/pfx/drive_c/shoe
bash begin.sh || exit 1
for s in 1-both-in-the-middle 2-one-moved 3-both-moved-old-size 4-finished; do
  for e in m3d cdw; do
    [ $s$e = 2-one-movedcdw ] && continue
    cp -p keep/$s/corner-shoe.m3d keep/$s/corner-shoe.cdw $X/
    m k:ctrl+o w:2 d:460,527 w:0.4 "t:C:\\shoe\\corner-shoe.$e" w:0.3 k:Return w:3; maxdoc >/dev/null
    if [ $e = m3d ]; then m 151,60 w:0.6 200,506 w:1.2 d:470,85 w:0.2 t:1 k:Return w:1 m:940,640 w:.5
    else m 218,60 w:0.6 290,248 w:1.5 m:940,640 w:.5; shot v-${s%%-*}-asis 1026x792+0+0; m 218,60 w:0.8 290,270 w:3 m:940,640 w:.5; fi
    shot v-${s%%-*}-$e 1026x792+0+0
    [ $e = m3d ] && { m 613,85 w:0.8 596,470 w:0.6 m:628,690 w:0.8; python3 orbit.py 90 180 1 .02; m k:Escape w:0.6 m:940,640 w:.5; shot v-${s%%-*}-outside 1026x792+0+0; }
  done
done; echo DONE
