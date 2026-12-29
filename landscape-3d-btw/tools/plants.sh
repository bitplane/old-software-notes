#!/bin/bash
# plants.sh : with the Plant Selector open: Local Conditions, Find By Name "rose", Find By Attributes.
# Sheet $OC_W/shots/plant-sheet.png
D="$(dirname "$(readlink -f "$0")")"; G="$D/g.py"; W=${OC_W:-$HOME/tmp/oc-try-landscape-3d-btw}
"$G" click 510 338 : sleep 5 : shot plant-1local; "$D/cancel.py"; sleep 3
"$G" click 268 261 : sleep 5 : shot plant-2name : type rose : sleep 2 : shot plant-3typed : key Return : sleep 6 : shot plant-4result; "$D/cancel.py"; sleep 3
"$G" click 66 158 : sleep 5 : click 510 261 : sleep 6 : shot plant-5attr
cd "$W/shots" && montage -label %t plant-[1-5]*.png -tile 3x -geometry 400x300+3+3 plant-sheet.png
