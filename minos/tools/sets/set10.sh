#!/bin/bash
# set10 - the first drawings once more, with the neutral date
cd ~/tmp/minos-learn; T=tools/make
$T empty w:.2
$T lines f:TOP w:.5 f:POLY "P3:0,0,0 30,0,0 30,20,10" f:SHAP "P3:0,30,5 20,30,5 20,45,5 5,40,5" f:CTR V:12 "L:-20,15,20" k:Return f:CDES "P3:-40,-40,0 -40,-20,0 -20,-20,0 -20,-30,10" f:CPAS "P3:0,-40,0 10,-30,0 20,-40,5 30,-20,5" f:ARC3 "L:40,-40,0 45,-30,0 40,-20,0" f:POLY "P3:-45,45,5" f:SEG2 "L:-50,0,0 -45,10,5"
$T circle-front f:FRON w:.5 f:CTR V:10 "L:5,20,10" k:Return
$T circle-top f:TOP w:.5 f:CTR V:10 "L:5,20,10" k:Return
$T rectangle-hole f:TOP w:.5 f:RECT "L:-40,-40,0 -10,-20,0" f:SHAP "P3:0,0,0 40,0,0 40,30,0 0,30,0" f:SHAP "P3:10,10,0 20,10,0 20,20,0" f:HOLE T:20,0 T:15,10 ok
$T line-string f:TOP w:.5 f:POLY "P3:0,0,0 30,0,0" f:ARC3 "L:30,0,0 40,10,0 30,20,0" k:Return f:CDES "P3:30,20,0 20,30,0 10,10,0 0,20,0" f:STR T:15,0 T:40,10 T:15,20.2 ok
$T solid-box f:BOX "L:-10,0,5 30,15,25"
$T solid-extrude f:SHAP "P3:-30,-20,0 10,-20,0 10,10,0 -20,20,0" f:CYL C:-10,-20 "L:0,0,0 5,0,25" ok
$T solid-extrude-hole f:SHAP "P3:0,0,0 40,0,0 40,30,0 0,30,0" f:SHAP "P3:10,10,0 20,10,0 20,20,0" f:HOLE C:0,15 C:15,10 ok f:CYL C:0,15 "L:0,0,0 0,0,12" ok
$T solid-round-bar f:CCYL "L:-20,5,0 20,5,10" V:8
$T solid-cone f:CONE "L:0,10,-10 0,10,20" V:15 V:6
$T solid-turned w:1 f:POLY "P3:10,0,-20 25,0,-20 25,0,0 15,0,20 10,0,20" f:REVO B:25,-10 w:.3 ok
$T solid-turned-angle w:1 f:SHAP "P3:10,0,-20 25,0,-20 25,0,0 15,0,20" f:REVO 200,70 w:.3 V:120 B:25,-10 "L:0,0,0 0,0,1" k:Return
$T solid-ruled f:TOP w:.5 f:POLY "P3:-40,-40,0 0,-40,0 0,-20,0" f:POLY "P3:-40,-30,20 -5,-30,20 -5,-20,20" f:RULE T:-20,-40 T:-20,-30 k:Return
$T solid-pipe f:SHAP "P3:0,-3,-3 0,3,-3 0,3,3 0,-3,6" f:POLY "P3:0,0,0 20,0,0 30,20,0 30,20,20" f:PIPE A:0,-3 C:10,0 ok
$T solid-swept-volume f:POLY "P3:0,30,0 0,40,0 0,40,20 0,35,25" f:SHAP "P3:-20,-30,0 20,-30,0 20,30,0 -20,30,0" f:EVVO A:40,10 C:0,-30 ok
$T solid-joined f:BOX "L:-20,-20,0 10,10,10" f:BOX "L:-5,0,-5 25,20,20" f:FUSE C:-20,0 C:25,5 ok w:.5
$T solid-common f:BOX "L:-20,-20,0 10,10,10" f:BOX "L:-5,0,-5 25,20,20" f:COMM C:-20,0 C:25,5 w:.5 ok
$T solid-cut f:BOX "L:-20,-20,0 20,20,20" f:CCYL "L:0,-30,10 0,30,10" V:6 k:Return f:BOX "L:5,5,15 30,30,30" f:CUT C:-20,0 C:-6,-25 C:30,20 ok w:.5
$T solid-box-minus-box f:BOX "L:-20,-20,0 20,20,20" f:BOX "L:5,5,15 30,30,30" f:CUT C:-20,0 C:30,20 ok w:.5
