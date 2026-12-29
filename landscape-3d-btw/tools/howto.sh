#!/bin/bash
# howto.sh : from the Designer, open the How-To Guide, visit the 8 chapter title pages and 4 estimators, go back.
# Sheet $OC_W/shots/howto-sheet.png
G="$(dirname "$(readlink -f "$0")")/g.py"; W=${OC_W:-$HOME/tmp/oc-try-landscape-3d-btw}
"$G" click 131 66 : sleep 12 : shot howto-00
n=1; for y in 185 216 245 276 307 337 368 400; do "$G" click 79 $y : sleep 7 : shot howto-ch$n : click 579 159 : sleep 4; n=$((n+1)); done
n=1; for y in 185 219 253 288; do "$G" click 340 $y : sleep 7 : shot howto-es$n : click 579 159 : sleep 4; n=$((n+1)); done
"$G" click 579 205 : sleep 8
cd "$W/shots" && montage -label %t howto-[0ce]*.png -tile 4x -geometry 400x300+3+3 howto-sheet.png
