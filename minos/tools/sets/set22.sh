#!/bin/bash
# set22 - shading with a lamp that is clicked, area, bringing back a deleted object, perspective
cd ~/tmp/minos-learn; export BOX=free PATH=$HOME/tmp/minos-learn/tools:$PATH
fresh; m f:TOP w:.4 f:BOX "L:-20,-20,0 20,20,20" z f:LAMP row:7 w:.3 "L:20,-30,40 0,0,0" k:Return z w:.5 f:AXO w:.5 f:SHAD w:.6 T:-29.4,-28.3 w:.6 shot:zm0 k:Return w:2.5 shot:zm1 k:Return w:2.5 shot:zm2; m z w:.5 shot:zm3
m f:TOP w:.4 f:SHAP "P3:30,30,0 40,30,0 40,50,0" z f:AREA w:.4 T:35,30 w:.3 shot:zm4 k:Return w:.4 shot:zm5 z f:DEST T:35,30 k:Return w:.4 z shot:zm6 f:RECO w:.6 shot:zm7 z f:PERS w:.8 shot:zm8
fresh; m rest:sun-sail w:1 z f:TOP w:.5 f:LAMP row:7 w:.3 "L:10,-40,60 0,0,24" k:Return z w:.5 f:AXO w:.5 shot:zn0 f:SHAD w:.6; nap
