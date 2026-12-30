#!/bin/bash
# boot.sh - in the box: stop my emulator, boot afresh (the boot task starts RiscCAD), open a blank drawing at 33%,
# park the Snap window right, the help bar at the bottom, and the Line and Arc toolboxes upright beside the paper.
T=$(cd "$(dirname "$0")" && pwd); export W=${W:-${T%/*}} DN=${DN:-378}
bash $T/stop.sh all >/dev/null; sleep 1; bash $T/start.sh >/dev/null; sleep 50
A="python3 $T/acorn.py"
$A c:835,510 w:6 g:44,7,900,30 w:1 c:450,300 w:2 g:7,40,7,495 w:1 c:450,300 w:1 k:F11 w:2 c:506,372 w:4
$A a:54,35 w:2 c:84,7 w:2 g:83,185,743,185 w:2 a:54,66 w:2 c:84,7 w:2 g:83,120,806,120 w:2 m:600,300 w:1 s:start
