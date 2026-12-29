#!/bin/bash
# view-menu.sh : every View menu command on the open drawing, one picture each (mixed.lnd: house, tree,
# sprinkler, overhead line, note). Writes $OC_W/shots/view-*.png and the sheet view-sheet.png.
G="$(dirname "$(readlink -f "$0")")/g.py"; W=${OC_W:-$HOME/tmp/oc-try-landscape-3d-btw}
m() { "$G" click 107 31 : sleep 1 : click 110 $1 : sleep ${3:-3} : shot view-$2; }
m 231 1labels
m 177 2nofoliage
m 195 3noutil
m 213 4notools
m 249 5noshadow
m 266 6nocoverage
for y in 177 195 213 249 266; do "$G" click 107 31 : sleep 1 : click 110 $y : sleep 2; done
m 134 7zoomout
m 134 8zoomout2
m 116 9zoomin
m 152 a-fit
cd "$W/shots" && montage -label %t view-*[a-z0-9].png -tile 3x -geometry 400x300+3+3 view-sheet.png
