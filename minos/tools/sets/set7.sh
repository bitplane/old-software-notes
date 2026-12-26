#!/bin/bash
# set7 - IGES of solids that were made flat first, IGES read back, more VRML, meshes
cd ~/tmp/minos-learn; W=boxes/free/pfx/drive_c/work; T=tools/make
export BOX=free PATH=$HOME/tmp/minos-learn/tools:$PATH
out() { x=$1; n=$2; shift 2; [ -e $W/$n.$x ] && mv $W/$n.$x keep/old/$n.$x.$(date +%s); m "$@" shot:i-$n k:Return w:.4 k:Return w:1 t:$n w:.3 k:Return w:1.5 shot:k-$n; ls -l $W/$n.$x; }
R() { fresh; m rest:$1 w:1 z f:TOP w:.5; }
F="row:4 row:4 row:1"
[ "$1" ] && { "$@"; nap; exit; }
fresh; m f:TOP w:.4 f:CCYL "L:-20,5,0 20,5,10" V:8 z; out igs solid-round-bar-direct "f:>IGS" w:.5 T:0,-3
R solid-round-bar; m f:POLD T:0,-3 k:Return w:.4 shot:zx0 z; out igs solid-round-bar "f:>IGS" w:.5 $F T:0,-3
R solid-cut; m f:DEST T:30,20 T:3,-30 k:Return w:.4 shot:zx1 z f:POLD T:12,5 k:Return w:.4 shot:zx2 z; out igs solid-cut "f:>IGS" w:.5 $F T:12,5
R solid-cut; m f:DEST T:30,20 T:3,-30 k:Return w:.4 z; out wrl solid-cut f:VRML w:.5 T:12,5
R solid-extrude-hole; m f:DEST T:15,10 k:Return T:15,10 k:Return z; out wrl solid-extrude-hole f:VRML w:.5 T:15,10
R text; out igs text "f:>IGS" w:.5 T:-20,-22.3
R surface-revolve; out igs surface-revolve "f:>IGS" w:.5 T:0,25
fresh; m f:TOP "f:IGS>" w:1 t:lines.igs k:Return w:1 shot:zx3 z saveall:iges-in-lines
fresh; m f:TOP "f:IGS>" w:1 t:solid-box-primitive.igs k:Return w:1 shot:zx4 z saveall:iges-in-box
R bracket; m f:MESH T:20,4 k:Return w:.4 shot:zx5 z saveall:solid-meshed
R patch; m f:POLD T:-10,10 k:Return w:.4 shot:zx6 z saveall:patch-made-flat
R surface-revolve; m f:MESH T:0,25 k:Return w:.4 z saveall:surface-meshed; ls -l $W/iges-in* $W/*meshed.ids $W/patch-made-flat.ids
nap
