#!/bin/bash
# shape.sh INDEX [coarse|fine] : Tools > Insert Simple Shape, INDEX'th line of the list (0 = the heading "Cone")
export DISPLAY=:121
cd ~/work/inquire-design
bash scripts/dismiss.sh
bash scripts/x.sh "k Escape" "k alt+t" "k h" "w 2" "c 452 341"
for i in $(seq 1 $1); do xdotool key Down; sleep .08; done
case $2 in coarse) bash scripts/x.sh "c 714 634" "k Home";; fine) bash scripts/x.sh "c 714 634" "k End";; esac
bash scripts/x.sh "s shape_$1$2" "c 507 692" "w 4"
