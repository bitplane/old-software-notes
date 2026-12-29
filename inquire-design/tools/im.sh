#!/bin/bash
# im.sh INDEX FILE SHOT : new project, then Project > Import > Model of C:\t\FILE with the INDEX'th "Files of type"
export DISPLAY=:121
cd ~/work/inquire-design
x=scripts/x.sh
bash scripts/new.sh
bash $x "k alt+p" "k i" "k m" "w 2" "c 733 722" "k Home"
for i in $(seq 1 $1); do xdotool key Down; sleep .1; done
bash $x "k Return" "c 631 692" "k End" "k shift+Home" "t C:\\t\\$2" "k Return" "w 4" "s ${3}_a"
bash scripts/dismiss.sh
bash $x "k alt+v" "k i" "w 2" "s ${3}_b"
