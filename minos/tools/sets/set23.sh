#!/bin/bash
# set23 - the two practice pieces, shaded
cd ~/tmp/minos-learn; export BOX=free PATH=$HOME/tmp/minos-learn/tools:$PATH
fresh; m rest:sun-sail w:1 z f:TOP w:.5 f:LAMP row:7 w:.3 "L:20,-60,45 0,0,24" k:Return z w:.5 f:AXO w:.7 shot:zo0 f:SHAD w:.6 T:-43,-39.6 w:1.5 shot:zo1
sed 's/^m saveall.*$/true/; s/^m f:FRON w:.7; shot p1h.*$/m f:LAMP row:7 w:.3 "L:60,-20,40 10,0,0" k:Return z f:AXO w:.7; shot p1i; m f:SHAD w:.6 T:-10.2,-41.7 w:1.5; shot p1j; nap/; s/^for n in post-foot.*$//' sets/prac1.sh > sets/prac1b.sh; grep -c 'saveall\|mv ' sets/prac1b.sh; bash sets/prac1b.sh
