# reopen.sh - restart twice and picture every drawing as opened from disk. Run in the box.
. "$(dirname "$0")/env.sh"; cd $W
timeout 100 bash tools/fresh.sh; P=reopen bash tools/d.sh all arc circle dim lb line lineheavy linehidden
timeout 100 bash tools/fresh.sh; P=reopen bash tools/d.sh points poly rect rectgrp text textbox textital
cd shots && montage -label %t -tile 3x -geometry 400x312+3+3 open-*.png ../shots/reopened-sheet.png
