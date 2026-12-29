#!/bin/bash
# ex.sh INDEX NAME : with something selected, export to C:\t\NAME as the INDEX'th entry of "Files of type" (0 = .idi)
export DISPLAY=:121
cd ~/work/inquire-design
x=scripts/x.sh
bash scripts/dismiss.sh
bash $x "k Escape" "k ctrl+e" "w 2" "c 731 681" "k Home"
for i in $(seq 1 $1); do xdotool key Down; sleep .1; done
bash $x "k Return" "c 628 651" "k End" "k shift+Home" "t C:\\t\\$2" "s exo_$2" "k Return" "w 3" "s exd_$2"
bash scripts/dismiss.sh
