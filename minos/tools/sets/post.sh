#!/bin/bash
# prac1 - practice piece: a new foot for a post, with a lap joint and two bolt holes (unit: cm)
cd ~/tmp/minos-learn; W=boxes/free/pfx/drive_c/work; export BOX=free PATH=$HOME/tmp/minos-learn/tools:$PATH
for n in post-foot post-foot-apart; do [ -e $W/$n.ids ] && mv $W/$n.ids keep/old/$n.ids.$(date +%s); done
S=$SECONDS; t() { echo "$((SECONDS-S)) s: $*"; }
B=(f:CCYL "L:5,-3,-1 5,13,-1" V:.6 k:Return w:.7 f:CCYL "L:5,-3,-9 5,13,-9" V:.6 k:Return z w:.7)
fresh; S=$SECONDS
m f:FRON w:1 f:SHAP "P3:0,0,-45 0,10,-45 0,10,5 0,5,3 0,5,-13 0,0,-15" w:1 "P3:0,0,-15 0,5,-13 0,5,3 0,10,5 0,10,45 0,0,45" z w:1; t outlines; shot p1a
m f:CYL N:10,-30 "L:0,0,0 10,0,0" ok w:1 N:0,30 "L:0,0,0 10,0,0" ok z w:1; t pulled; shot p1b
m "${B[@]}" f:CUT N:10,-30 N:-2,-.4 N:-2,-8.4 ok z w:1; t foot cut; shot p1c
m "${B[@]}" f:CUT N:0,30 N:-2,-.4 N:-2,-8.4 ok z w:1; t post cut; shot p1d
m saveall:post-foot; t saved
m f:AXO w:1 f:MOVE T:-20.4,-7.07 w:.5; shot p1e; m "L:0,0,0 0,25,0" k:Return w:.7 z w:.5; t post moved aside
m f:AXO w:.7; shot p1f; m 505,841 T:28.6,-7.07 k:Escape z w:.5 f:AXO w:.7; t foot coloured; shot p1g
m f:FRON w:.7; shot p1h; m z saveall:post-foot-apart; t saved; nap; ls -l $W/post-foot*.ids
