#!/bin/bash
# set8 - corners of known angles, coloured solids, another unit, hidden parts in a set, faces made into a solid
cd ~/tmp/minos-learn; W=boxes/free/pfx/drive_c/work; T=tools/make
export BOX=free PATH=$HOME/tmp/minos-learn/tools:$PATH
$T corner-angles f:TOP w:.4 f:SHAP "P3:0,-25,0 15,-25,0 29.095,-19.87,0 39.702,-9.263,0 43.584,5.226,0 38.454,19.321,0 25.464,26.821,0 10.975,22.939,0" f:CYL T:7,-25 "L:0,0,0 0,0,12" ok z f:FRON w:.5 shot:zy0 f:AXO w:.5 shot:zy1
$T solid-coloured f:TOP w:.4 f:BOX "L:-20,-20,0 20,20,20" z f:BOX "L:5,5,15 30,30,30" z 471,858 T:-20,0 k:Escape z 471,841 T:30,20 k:Escape z shot:zy2 f:CUT T:-20,0 T:30,20 ok z shot:zy3
fresh; m f:SEST w:.6 shot:zy4 k:Escape; m z f:FILE w:.4 shot:zy5
$T faces-to-solid f:TOP w:.4 f:SHAP "P3:0,0,0 0,30,0 30,0,0" z f:SHAP "P3:0,0,0 30,0,0 0,0,20" z f:SHAP "P3:0,0,0 0,0,20 0,30,0" z f:SHAP "P3:30,0,0 0,30,0 0,0,20" z f:AXO w:.5 shot:zy6 f:PAST w:.4 555,470 shot:zy7 k:Escape z
nap
