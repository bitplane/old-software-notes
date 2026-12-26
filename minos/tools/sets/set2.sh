#!/bin/bash
# set2 - copies, colours, texts, hatch, lights, planes, sets of parts, flat drawings
cd ~/tmp/minos-learn; T=tools/make
L=(f:TOP w:.4 f:SHAP "P3:0,0,0 20,0,0 20,8,0 6,8,0 6,20,0 0,20,0" f:CYL T:10,0 "L:0,0,0 0,0,12" ok z)
$T bracket "${L[@]}"
$T bracket-moved-copy "${L[@]}" f:MOVE T:20,4 row:3 "L:0,0,0 -30,10,5" w:.3 shot:zs0 k:Return z
$T bracket-moved "${L[@]}" f:MOVE T:20,4 "L:0,0,0 -30,10,5" w:.3 k:Return z
$T bracket-turned-copy "${L[@]}" f:ROTA T:20,4 row:3 "L:0,-10,0 0,-10,1" V:90 k:Return z
$T bracket-mirrored-copy "${L[@]}" f:SYM T:20,4 row:2 "L:0,-20,0 1,-20,0 0,-20,1" k:Return z
$T bracket-scaled-copy "${L[@]}" f:SCAL T:20,4 V:0.5 row:3 row:6 P:30,30,0 k:Return z
$T bracket-three-copies "${L[@]}" f:MOVE T:20,4 row:3 row:2 w:.3 V:3 shot:zs1 "L:0,0,0 -20,0,0" k:Return z
$T bracket-copies-as-set "${L[@]}" f:MOVE T:20,4 row:3 row:4 row:2 w:.3 V:3 shot:zs2 "L:0,0,0 -20,0,0" k:Return z shot:zs3
$T hatch f:TOP w:.4 f:SHAP "P3:0,0,0 20,0,0 20,8,0 6,8,0 6,20,0 0,20,0" z f:HTCH V:2 T:10,0 k:Return z
$T text f:TOP w:.4 f:TEXT V:PLATE P:-20,0,0 k:Return z
$T text-turned f:TOP w:.4 f:TEXT V:PLATE row:8 w:.3 V:30 row:9 P:-20,0,0 shot:zs4 k:Return z
$T colours f:TOP w:.4 f:POLY "P3:-40,-40,0 -40,20,0" z f:POLY "P3:-30,-40,0 -30,20,0" z f:POLY "P3:-20,-40,0 -20,20,0" z f:POLY "P3:-10,-40,0 -10,20,0" z 471,841 T:-40,0 k:Escape 471,858 T:-30,0 k:Escape 437,841 T:-20,0 k:Escape shot:zs5
$T pen-styles f:TOP w:.4 f:POLY "P3:-40,-40,0 -40,20,0" z f:POLY "P3:-30,-40,0 -30,20,0" z f:POLY "P3:-20,-40,0 -20,20,0" z 443,825 w:.3 shot:zs6 488,841 T:-40,0 k:Escape 476,825 w:.3 shot:zs7 488,841 T:-30,0 k:Escape shot:zs8
$T lights f:TOP w:.4 f:LAMP row:6 P:30,30,30 k:Return z f:LAMP row:7 "L:0,0,40 10,10,0" k:Return z f:LAMP k:Return shot:zs9 z
$T plane f:TOP w:.4 f:PL3P "L:0,30,0 20,30,0 0,40,10" k:Return z
$T assembly f:TOP w:.4 f:BOX "L:-40,-40,0 -20,-20,10" z f:BOX "L:0,0,0 20,30,10" z f:ASSY T:-30,-40 T:10,0 k:Return shot:zsa z
$T flat-drawing f:BOX "L:-20,-20,0 20,20,20" z f:BOX "L:5,5,15 30,30,30" z f:CUT C:-20,0 C:30,20 ok z f:DSGN 800,600 C:-20,0 k:Return shot:zsb k:Return z shot:zsc
