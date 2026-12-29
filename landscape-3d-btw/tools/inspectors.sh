#!/bin/bash
# inspectors.sh : open the test drawings, double-click one item of each kind, photograph the box, Cancel it.
# Sheet $OC_W/shots/insp-sheet.png. Screen position of a point x,y (ft) at first zoom: 214+5.37x, 500-5.37y.
D="$(dirname "$(readlink -f "$0")")"; G="$D/g.py"; W=${OC_W:-$HOME/tmp/oc-try-landscape-3d-btw}
i() { "$G" dclick $2 $3 : sleep 4 : shot insp-$1; "$D/cancel.py"; sleep 2; }
"$D/open.sh" struct; i 1deck 277 270; i 2pool 405 270; i 3gazebo 616 90; i 4shed 277 130
"$D/open.sh" other;  i 5pond 405 130; i 6fountain 232 90; i 7boulder 488 90
"$D/open.sh" lot;    i 8road 277 130
"$D/open.sh" trees;  i 9tree 232 90
"$D/open.sh" plants; i a-hedge 405 130; i b-cover 533 130
cd "$W/shots" && montage -label %t insp-[0-9a-b]*.png -tile 4x -geometry 400x300+3+3 insp-sheet.png
