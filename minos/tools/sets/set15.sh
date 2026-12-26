#!/bin/bash
# set15 - the unit setting; replacing the tool; shading with a light; the volume
cd ~/tmp/minos-learn; T=tools/make; export BOX=free PATH=$HOME/tmp/minos-learn/tools:$PATH
$T cut-tool-replaced f:TOP w:.4 f:BOX "L:-20,-20,0 20,20,20" z f:BOX "L:5,5,15 30,30,30" z f:CCYL "L:10,-30,20 10,30,20" V:6 k:Return z f:CUT T:-20,0 T:30,20 ok z f:BEGT w:.4 T:12,5 k:Return w:.5 f:REPL w:.4 722,241 w:.4 T:4,-27 w:.6 shot:zd3 k:Return w:.6 shot:zd4 z f:ENDG w:.8 shot:zd5
fresh; m rest:solid-cut w:1 z f:TOP w:.4 f:DEST T:30,20 T:3,-30 k:Return w:.4 z f:VOLU w:.4 T:12,5 w:.2 shot:zf0 k:Return w:.2 shot:zf1 w:.5 k:Return w:.4 shot:zf2 z f:GRAV T:12,5 w:.2 shot:zf3 k:Return w:.3 shot:zf4 z
m z f:LAMP w:.5 shot:zf5 k:Return w:.5 shot:zf6; m row:6 w:.3 shot:zf7
fresh; m z f:FILE w:.5 82,152 w:.8 1000,300 w:.8 row:7 w:.6 shot:zf8 row:7 w:.6 shot:zf9
nap
