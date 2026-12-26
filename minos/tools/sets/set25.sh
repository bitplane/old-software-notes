#!/bin/bash
# set25 - ending the tree of steps; zoom keys with the mouse in the view
cd ~/tmp/minos-learn; export BOX=free PATH=$HOME/tmp/minos-learn/tools:$PATH
fresh; m rest:solid-box-minus-box w:1 z f:TOP w:.5 f:BEGT w:.4 T:12,5 k:Return w:.6 shot:zr0 f:ENDG w:.6 k:Return w:.8 shot:zr1 z w:.4 f:AXO w:.7 shot:zr2
m m:700,450 w:.3 k:Prior w:.8 shot:zr3 k:Next w:.8 k:Next w:.8 shot:zr4 k:Up w:.8 shot:zr5 m:900,300 w:.2 k:End w:.8 shot:zr6 k:Up w:.8 m:700,450 k:Right w:.8 shot:zr7
nap
