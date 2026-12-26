#!/bin/bash
# set19 - exports again, with clicks in the right places
cd ~/tmp/minos-learn; W=boxes/free/pfx/drive_c/work; export BOX=free PATH=$HOME/tmp/minos-learn/tools:$PATH
out() { x=$1; n=$2; shift 2; [ -e $W/$n.$x ] && mv $W/$n.$x keep/old/$n.$x.$(date +%s); m "$@" shot:i-$n k:Return w:.4 k:Return w:1 t:$n w:.3 k:Return w:1.5 shot:k-$n; ls -l $W/$n.$x; }
R() { fresh; m rest:$1 w:1 z f:TOP w:.5; }
R surface-revolve; out wrl surface-revolve f:VRML w:.5 T:-5,0
R surface-revolve; out igs surface-revolve "f:>IGS" w:.5 T:-5,0
R surface-revolve; m f:MESH T:-5,0 k:Return w:.4 shot:zj0 z; mv $W/surface-meshed.ids keep/old/; m saveall:surface-meshed
R solid-turned; out wrl solid-turned f:VRML w:.5 T:-5,0
R solid-turned; m f:POLD T:-5,0 k:Return w:.4 z; out igs solid-turned "f:>IGS" w:.5 T:-5,0
R text; out igs text "f:>IGS" w:.5 T:-20,-25
R lines; out igs points-lines "f:>IGS" w:.5 T:-45,45 T:-47.5,5
R patch; m f:POLD T:-10,-40 k:Return z; m f:VOLU w:.3 T:-10,-40 w:.4 shot:zj1
nap
