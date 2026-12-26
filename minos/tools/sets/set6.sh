#!/bin/bash
# set6 - views, all colours, pen styles, hidden and destroyed things, a cut in a cut, other curves
cd ~/tmp/minos-learn; T=tools/make
$T views f:TOP w:.4 f:FRON w:.4 f:LEFT w:.4 f:BOT w:.4 f:DOS w:.4 f:RIGH w:.4 f:PERS w:.4 f:2D w:.4 shot:zw0 f:AXO w:.4 z
C=(); i=0; for y in 841 858; do for x in 437 454 471 488 505 522 539; do C+=($x,$y "T:$((-44+6*i)),0" k:Escape); i=$((i+1)); done; done
L=(); for i in $(seq 0 13); do L+=(f:POLY "P3:$((-44+6*i)),-40,0 $((-44+6*i)),20,0" z); done
$T colours-all f:TOP w:.4 "${L[@]}" "${C[@]}" z shot:zw1
S=(); for i in 0 1 2 3 4 5 6; do S+=(476,825 w:.2 471,841 "T:$((-44+6*i)),0" k:Escape); done
W=(); for i in 7 8 9 10 11 12; do W+=(443,825 w:.2 471,841 "T:$((-44+6*i)),0" k:Escape); done
$T pen-styles-all f:TOP w:.4 "${L[@]}" "${S[@]}" shot:zw2 "${W[@]}" z shot:zw3
$T hidden f:TOP w:.4 f:BOX "L:-40,-40,0 -20,-20,10" z f:BOX "L:0,0,0 20,30,10" z f:ERA T:-30,-40 k:Return z shot:zw4
$T destroyed f:TOP w:.4 f:BOX "L:-40,-40,0 -20,-20,10" z f:BOX "L:0,0,0 20,30,10" z f:DEST T:-30,-40 k:Return z shot:zw5
$T cut-in-cut f:TOP w:.4 f:BOX "L:-20,-20,0 20,20,20" z f:BOX "L:5,5,15 30,30,30" z f:BOX "L:-30,-10,5 -10,5,12" z f:CUT T:-20,0 T:30,20 ok z f:CUT T:12,5 T:-30,0 ok z shot:zw6
$T cut-only-steps f:TOP w:.4 f:BOX "L:-20,-20,0 20,20,20" z f:BOX "L:5,5,15 30,30,30" z f:CUT T:-20,0 T:30,20 ok z f:DBRP w:.4 shot:zw7 T:12,5 k:Return z shot:zw8
$T curves-degree f:TOP w:.4 f:CDES "P3:-40,-40,0 -20,-60,0 0,-40,0" z f:CDES "P3:-40,0,0 -30,20,0 -20,-20,0 -10,20,0 0,-20,0 10,0,10" z f:CPAS "P3:-40,30,0 -20,40,0 0,30,5 20,40,0 30,30,0" z shot:zw9
