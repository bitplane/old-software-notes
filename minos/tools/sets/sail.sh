#!/bin/bash
# prac2 - practice piece: a sun sail between four posts (dm)
cd ~/tmp/minos-learn; W=boxes/free/pfx/drive_c/work; export BOX=free PATH=$HOME/tmp/minos-learn/tools:$PATH
S=$SECONDS; t() { echo "$((SECONDS-S)) s: $*"; }
fresh; S=$SECONDS
m f:TOP w:1 f:CDES "P3:-20,-25,24 -13,-12,23 -13,12,27 -20,25,30" w:1 "P3:20,-25,28 13,-12,25 13,12,22 20,25,22" z w:1; t two long edges; shot p2a
m f:CDES "P3:-7,-19,22 -5,-8,23 -5,8,24 -7,19,26" w:1 "P3:7,-19,24 5,-8,23 5,8,22 7,19,22" z w:1; t two inner rows; shot p2b
m f:PATD T:-14.8,0 T:-5.5,0 T:5.5,0 T:14.8,0 k:Return w:.6 shot:p2c k:Return z w:1; t sail; shot p2d
m f:CCYL "L:-20,-25,0 -20,-25,25" V:.6 k:Return w:.5 f:CCYL "L:-20,25,0 -20,25,31" V:.6 k:Return w:.5 f:CCYL "L:20,-25,0 20,-25,29" V:.6 k:Return w:.5 f:CCYL "L:20,25,0 20,25,23" V:.6 k:Return z w:1; t posts; shot p2e
m f:BOX "L:-22,-27,-1 22,27,0" z f:AXO w:1; t ground; shot p2f
m saveall:sail-try; t saved
m f:SHAD w:.6 k:Return w:3; shot p2g; nap; ls -l $W/sail-try.ids
