#!/bin/bash
# set1 - the test drawings: name, then the words for m. Views: T = full top view, C = small top view of the four
cd ~/tmp/minos-learn; T=tools/make
SQ='f:SHAP "P3:0,0,0 30,0,0 30,20,0 0,10,0"'
$T patch-row-order f:TOP w:.5 f:POLY "P3:-40,-40,0 20,-40,20" f:POLY "P3:-40,-20,10 20,-20,10" f:POLY "P3:-40,20,0 20,20,0" f:PATD T:-20,-40 T:-20,-20 T:-20,20 k:Return
$T patch-limited f:TOP w:.5 f:POLY "P3:-40,-40,0 20,-40,20" f:POLY "P3:-40,-20,10 20,-20,10" f:POLY "P3:-40,20,0 20,20,0" f:PATD T:-20,-40 T:-20,-20 T:-20,20 k:Return z f:LIMP T:20,-10 V:0.25 V:0.5 V:0 V:0.75 shot:zp1 k:Return
$T surface-ruled f:TOP w:.5 f:CDES "P3:-40,-40,0 -20,-50,0 0,-30,0 20,-40,0" f:CDES "P3:-40,0,20 -20,10,20 0,-10,20 20,0,20" f:RULE row:2 T:-40,-40 T:-40,0 k:Return
$T solid-ruled f:TOP w:.5 f:SHAP "P3:-30,-30,0 20,-30,0 20,20,0 -30,20,0" f:SHAP "P3:-20,-15,25 5,-20,25 10,15,25 -15,10,25" f:RULE T:-30,0 T:-17,0 shot:zp2 k:Return shot:zp3
$T surface-ruled-three f:TOP w:.5 f:POLY "P3:-40,-40,0 20,-40,0" f:POLY "P3:-40,-10,20 20,-10,10" f:POLY "P3:-40,20,0 20,30,0" f:RULE row:2 T:-20,-40 T:-20,-10 T:-20,23.3 k:Return
$T surface-extrude f:TOP w:.5 f:SHAP "P3:-30,-20,0 10,-20,0 10,10,0 -20,20,0" f:CYL row:2 row:1 T:-10,-20 "L:0,0,0 5,0,25" ok shot:zp4
$T surface-revolve f:POLY "P3:10,0,-20 25,0,-20 25,0,0 15,0,20 10,0,20" f:REVO row:4 row:1 B:25,-10 w:.3 ok shot:zp5
$T arcs-circles f:TOP w:.5 f:CTR R:12 P:-30,-30,0 k:Return z f:CIR3 "L:0,-40,0 20,-40,0 10,-20,5" z f:CIR2 "L:0,10,0 20,10,0" z f:ARC3 "L:-40,20,0 -30,30,0 -20,20,0" z shot:zp6
$T corner-rounded f:TOP w:.5 f:POLY "P3:-40,-40,0 20,-40,0 20,20,0" f:FILT R:15 T:-10,-40 shot:zp7 T:20,-10 shot:zp8 ok
$T names f:BOX "L:-10,0,5 30,15,25" z f:NAME C:-10,5 V:TRAY z f:POLY "P3:-40,-20,0 -30,-20,0" f:NAME C:-35,-20 V:EDGE_1 z shot:zp9
