#!/bin/bash
# final - copy the drawings to their final names, open each after a restart, take its picture
cd ~/tmp/minos-learn; W=boxes/free/pfx/drive_c/work; export BOX=free PATH=$HOME/tmp/minos-learn/tools:$PATH
while read -r a b; do [ -e "$W/$a.ids" ] && [ ! -e "$W/$b.ids" ] && cp -p "$W/$a.ids" "$W/$b.ids"; done <<X
arcs-circles arcs
colours-all colours14
pen-styles-all pen-styles14
cell-link link
cell-link-moved link-moved
cell-link-turned link-turned
cell-link-mirrored link-mirrored
cell-link-scaled link-scaled
cell-link-named-library link-named
cell-link-broken link-broken
sail-try sun-sail
X
out() { x=$1; n=$2; shift 2; [ -e $W/$n.$x ] && mv $W/$n.$x keep/old/$n.$x.$(date +%s); m "$@" k:Return w:.4 k:Return w:1 t:$n w:.3 k:Return w:1.5; ls -l $W/$n.$x; }
fresh; m rest:solid-box w:1 z f:TOP w:.5; out igs solid-box "f:>IGS" w:.5 T:-10,7
fresh; m rest:sun-sail w:1 z f:TOP w:.5; out wrl sun-sail f:VRML w:.5 T:0,0 T:-20.6,-25 T:-20.6,25 T:20.6,-25 T:20.6,25 T:-22,0
bash sets/reopen.sh $(cat sets/names)
