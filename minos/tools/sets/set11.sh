#!/bin/bash
# set11 - IGES in, measuring, shading, plotting, sets, a locked library
cd ~/tmp/minos-learn; W=boxes/free/pfx/drive_c/work; T=tools/make
export BOX=free PATH=$HOME/tmp/minos-learn/tools:$PATH
R() { fresh; m rest:$1 w:1 z f:TOP w:.5; }
[ "$1" ] && { "$@"; nap; exit; }
fresh; m f:TOP "f:IGS>" w:1 t:lines.igs k:Return w:1 1133,144 w:.4 shot:za0 z saveall:iges-in-lines
fresh; m f:TOP "f:IGS>" w:1 t:solid-box-primitive.igs k:Return w:1 1133,144 w:.4 z saveall:iges-in-box
fresh; m f:TOP "f:IGS>" w:1 t:solid-cut.igs k:Return w:1.5 1133,144 w:.4 f:AXO w:.5 shot:za1 z saveall:iges-in-cut
R solid-cut; m f:DEST T:30,20 T:3,-30 k:Return w:.4 z f:VOLU T:12,5 k:Return w:.6 shot:za2 z f:AREA T:12,5 k:Return w:.6 shot:za3 z f:GRAV T:12,5 k:Return w:.6 shot:za4 z f:SIZE T:12,5 k:Return w:.6 shot:za5 z f:ANAL T:12,5 k:Return w:.6 shot:za6 z
R solid-cut; m f:DEST T:30,20 T:3,-30 k:Return w:.4 z f:AXO w:.5 shot:za7 f:SHAD w:.5 shot:za8 k:Return w:2 shot:za9
R text; m "f:>IGS" w:.5 T:-20,-19.5 shot:zb0
R surface-revolve; m "f:>IGS" w:.5 T:-25,0 shot:zb1
fresh; m f:CNLB w:.5 shot:zb2 z f:FILE w:.3 f:REST w:1.5 shot:zb3 k:Escape
nap
