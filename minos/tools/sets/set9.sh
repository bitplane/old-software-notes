#!/bin/bash
# set9 - changing a solid through its tree of steps
cd ~/tmp/minos-learn; W=boxes/free/pfx/drive_c/work; T=tools/make
export BOX=free PATH=$HOME/tmp/minos-learn/tools:$PATH
C=(f:TOP w:.4 f:BOX "L:-20,-20,0 20,20,20" z f:BOX "L:5,5,15 30,30,30" z f:CUT T:-20,0 T:30,20 ok z)
fresh; m "${C[@]}" f:BEGT w:.4 shot:zz0 T:12,5 k:Return w:.4 shot:zz1 f:DGRF w:.6 shot:zz2 f:DBRP w:.5 shot:zz3 T:12,5 k:Return w:.4 shot:zz4 f:REPL w:.4 shot:zz5 k:Escape f:GDEL w:.4 shot:zz6 k:Escape f:CPUT w:.5 shot:zz7 k:Return f:ENDG w:.5 shot:zz8 z saveall:cut-tree
nap
