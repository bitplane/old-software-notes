#!/bin/bash
# set12 - session settings; colours inside pulled solids, turned solids and sets
cd ~/tmp/minos-learn; T=tools/make; export BOX=free PATH=$HOME/tmp/minos-learn/tools:$PATH
fresh; m z f:FILE w:.5 82,152 w:.8 shot:zc0; nap
$T colour-in-steps f:TOP w:.4 f:SHAP "P3:0,0,0 30,0,0 0,20,0" z 471,841 T:15,0 k:Escape z f:CYL T:15,0 "L:0,0,0 0,0,10" ok z f:BOX "L:-30,-30,0 -10,-20,20" z f:BOX "L:-30,-10,0 -10,5,20" z 471,858 T:-20,-30 k:Escape z f:ASSY T:-20,-30 T:-20,-10 k:Return k:Return z shot:zc1
