#!/bin/bash
# set17 - more VRML, IGES of the practice pieces
cd ~/tmp/minos-learn; W=boxes/free/pfx/drive_c/work; export BOX=free PATH=$HOME/tmp/minos-learn/tools:$PATH
out() { x=$1; n=$2; shift 2; [ -e $W/$n.$x ] && mv $W/$n.$x keep/old/$n.$x.$(date +%s); m "$@" shot:i-$n k:Return w:.4 k:Return w:1 t:$n w:.3 k:Return w:1.5 shot:k-$n; ls -l $W/$n.$x; }
R() { fresh; m rest:$1 w:1 z f:TOP w:.5; }
R bracket-mirrored-copy; out wrl bracket-mirrored-copy f:VRML w:.5 T:20,-44
R surface-revolve; out wrl surface-revolve f:VRML w:.5 T:0,25
R solid-turned; out wrl solid-turned f:VRML w:.5 T:0,25
R solid-turned; m f:POLD T:0,25 k:Return w:.4 z; out igs solid-turned "f:>IGS" w:.5 T:0,25
R sail-try; out wrl sail-try f:VRML w:.5 T:0,0 T:-20.6,-25 T:-20.6,25 T:20.6,-25 T:20.6,25 T:-22,0
R sail-try; m f:LAMP w:.5 shot:zh0 k:Return w:.3 k:Return w:.5 shot:zh1; m z f:AXO w:.4 f:SHAD w:.5 shot:zh2
nap
