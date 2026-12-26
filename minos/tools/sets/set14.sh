#!/bin/bash
# set14 - rounding between two lines, projection, crossing, chamfers, mesh of a solid only, second fonts, hatch kinds
cd ~/tmp/minos-learn; T=tools/make; export BOX=free PATH=$HOME/tmp/minos-learn/tools:$PATH
$T corner-between-lines f:TOP w:.4 f:POLY "P3:-30,-30,0 20,-30,0" z f:POLY "P3:20,-30,0 20,20,0" z f:FILT w:.4 shot:ze0 V:8 w:.3 T:0,-30 T:20,0 w:.5 shot:ze1 k:Return
$T text-fonts f:TOP w:.4 f:TEXT w:.4 V:PLATE row:2 w:.3 shot:ze2 row:2 w:.3 shot:ze3 P:-20,-20,0 k:Return z
$T hatch-kinds f:TOP w:.4 f:SHAP "P3:0,0,0 20,0,0 20,20,0 0,20,0" z f:HTCH w:.4 row:3 w:.4 shot:ze4 row:3 w:.3 shot:ze5 row:3 w:.3 shot:ze6 T:10,0 k:Return z
$T solid-meshed f:TOP w:.4 f:BOX "L:0,0,0 30,20,10" z f:MESH T:15,0 k:Return w:.4 shot:ze7 k:Return z
$T relative-points f:TOP w:.4 f:POLY "P3:10,5,0" z f:SHAP w:.3 k:n w:.3 "R:X10,Y10,Z0" w:.3 "V:DX20,DY0" "V:DX0,DY15" k:Return w:.3 shot:ze8 k:Return z
