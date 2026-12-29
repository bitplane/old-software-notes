#!/bin/bash
# menu.sh X,Y [X,Y ...] : hold the right button on the Project title, pass the points, release on the last.
# Item positions (request coordinates): Project New 118,71  Load 118,86  Save 118,103  Save as 118,122
#   Import 118,157  Export 118,174  Print 118,191  About 118,226  Quit 118,261
#   Save as subitems x=255: Taq 123, GDEM 141, GDSM 157
#   Export subitems x=270: Ascii 178, Binary 195, Colour Ilbm 212, Gray Ilbm 230, Vista DEM 247
#   For a submenu pass 120,100  118,Yparent  180,Yparent  Xsub,Yparent  Xsub,Ysub
python3 "$(dirname "$0")"/drive.py ${D:-157} 120,53 down:3 "$@" sleep:0.3 up:3 sleep:2 shot:menu
