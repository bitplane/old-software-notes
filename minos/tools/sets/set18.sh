#!/bin/bash
# set18 - fonts, hatch kinds, relative points; shading with a lamp; the unit in the file
cd ~/tmp/minos-learn; T=tools/make; export BOX=free PATH=$HOME/tmp/minos-learn/tools:$PATH
$T text-fonts f:TOP w:.4 f:TEXT V:PLATE row:2 w:.3 V:2 row:9 w:.3 shot:zi0 P:-20,0,0 k:Return z f:TEXT V:PLATE row:2 w:.3 V:3 row:9 w:.3 P:10,0,0 k:Return z
$T hatch-plastic f:TOP w:.4 f:SHAP "P3:0,0,0 20,0,0 20,8,0 6,8,0 6,20,0 0,20,0" z f:HTCH V:2 row:3 w:.4 row:4 w:.3 shot:zi1 T:10,0 k:Return z
$T relative-points f:TOP w:.4 f:SHAP w:.3 k:n w:.35 V:X10,Y10,Z0 V:DX20 V:DY15 k:Return w:.3 k:Return w:.3 z
fresh; m f:TOP w:.4 f:BOX "L:-20,-20,0 20,20,20" z f:LAMP row:7 w:.3 "L:20,-30,40 0,0,0" k:Return z w:.5 f:AXO w:.5 shot:zi2 f:SHAD w:.5; m k:n w:.2 k:Escape w:.2; xdotool search --name MINOS >/dev/null; m z f:SHAD w:.5 shot:zi3 k:Return w:1 shot:zi4
fresh; m z f:FILE w:.5 82,152 w:.8 1000,300 w:.6 row:7 w:.6 shot:zi5 k:Return w:1 shot:zi6
$T unit-cm f:BOX "L:0,0,0 30,20,10"
fresh; m z f:FILE w:.5 82,152 w:.8 1000,300 w:.6 shot:zi7; nap
