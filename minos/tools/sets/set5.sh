#!/bin/bash
# set5 - the same drawings written as IGES and VRML. ig NAME DRAWING WORDS...: open DRAWING, start the export, run the words, save as NAME
cd ~/tmp/minos-learn; W=boxes/free/pfx/drive_c/work
export BOX=free PATH=$HOME/tmp/minos-learn/tools:$PATH
ig() { n=$1; d=$2; shift 2; [ -e $W/$n.igs ] && mv $W/$n.igs keep/old/$n.igs.$(date +%s); fresh; m rest:$d w:1 z f:TOP w:.5 "f:>IGS" w:.5 "$@" shot:i-$n k:Return w:.4 k:Return w:1 shot:j-$n t:$n w:.3 k:Return w:1.5 shot:k-$n; ls -l $W/$n.igs; }
wr() { n=$1; d=$2; shift 2; [ -e $W/$n.wrl ] && mv $W/$n.wrl keep/old/$n.wrl.$(date +%s); fresh; m rest:$d w:1 z f:TOP w:.5 "f:VRML" w:.5 "$@" shot:i-$n k:Return w:.4 k:Return w:1 shot:j-$n t:$n w:.3 k:Return w:1.5 shot:k-$n; ls -l $W/$n.wrl; }
[ "$1" ] && { "$@"; nap; exit; }
F="row:4 row:4 row:1"; G="row:4 row:1"
ig solid-turned-angle-primitive solid-turned-angle T:12.5,21.6
ig solid-turned-angle-faces solid-turned-angle $F T:12.5,21.6
wr solid-turned-angle solid-turned-angle T:12.5,21.6
ig cell-copy-primitive cell-copy T:20,4
ig cell-copy-faces cell-copy $F T:20,4
ig solid-round-bar-primitive solid-round-bar T:0,-3
ig solid-cone-primitive solid-cone T:0,-5
ig patch patch T:-10,10
ig surface-revolve surface-revolve T:17.7,17.7
ig surface-ruled surface-ruled T:-10,-20
ig text text T:-20,-25
ig solid-cut-csg solid-cut $G T:-20,0
ig solid-cut-primitive solid-cut T:12,5
ig solid-cut-faces solid-cut $F T:12,5
wr solid-extrude-hole solid-extrude-hole T:15,10
nap
