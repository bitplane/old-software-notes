#!/bin/bash
# slope-menu.sh : Slope view: Dig to -3' over a patch of house.lnd, save dig1, Smooth it, save smooth1,
# then the other three Tilt arrows and Reset. Sheet $OC_W/shots/slope-sheet.png.
G="$(dirname "$(readlink -f "$0")")/g.py"; S="$(dirname "$(readlink -f "$0")")/save.sh"
W=${OC_W:-$HOME/tmp/oc-try-landscape-3d-btw}
"$G" key ctrl+o : sleep 2 : type house.lnd : key Return : sleep 5 : click 63 110 : sleep 5
"$G" click 53 219 : sleep 1 : click 102 328 : sleep 1 : shot slope-0before
for y in 400 420 440; do "$G" drag 330 $y 560 $y : sleep 3; done
"$G" shot slope-1dig; "$S" dig1
"$G" click 53 314 : sleep 2 : shot slope-2smoothsel
for y in 390 400 420 440 450; do "$G" drag 320 $y 570 $y : sleep 3; done
"$G" shot slope-3smooth; "$S" smooth1
"$G" click 43 390 : sleep 4 : shot slope-4left : click 91 440 : sleep 3 : click 134 390 : sleep 4 : shot slope-5right
"$G" click 91 440 : sleep 3 : click 91 405 : sleep 4 : shot slope-6bottom : click 91 440 : sleep 3 : shot slope-7reset
cd "$W/shots" && montage -label %t slope-[0-7]*.png -tile 4x -geometry 400x300+3+3 slope-sheet.png
