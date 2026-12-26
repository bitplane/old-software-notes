#!/bin/bash
# set13 - replacing a part in the tree of steps, faces made into a solid
cd ~/tmp/minos-learn; T=tools/make; export BOX=free PATH=$HOME/tmp/minos-learn/tools:$PATH
$T cut-tool-replaced f:TOP w:.4 f:BOX "L:-20,-20,0 20,20,20" z f:BOX "L:5,5,15 30,30,30" z f:CCYL "L:10,-30,20 10,30,20" V:6 k:Return z f:CUT T:-20,0 T:30,20 ok z shot:zd0 f:BEGT w:.4 T:12,5 k:Return w:.5 shot:zd1 f:REPL w:.4 722,241 w:.4 shot:zd2 T:10,-28 w:.6 shot:zd3 k:Return w:.6 shot:zd4 z f:ENDG w:.8 shot:zd5
$T faces-to-solid f:TOP w:.4 f:SHAP "P3:0,0,0 0,30,0 30,0,0" z f:SHAP "P3:0,0,0 30,0,0 0,0,20" z f:SHAP "P3:0,0,0 0,0,20 0,30,0" z f:SHAP "P3:30,0,0 0,30,0 0,0,20" z f:AXO w:.5 f:PAST w:.4 510,430 490,300 750,300 620,480 w:.3 shot:zd6 k:Return w:.4 shot:zd7 k:Return z
