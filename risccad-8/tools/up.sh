# up.sh - (re)start and open an empty drawing, Snap box moved right, help bar at the bottom. Run in the box.
. "$(dirname "$0")/env.sh"; cd $W
BOOT=${BOOT:-35} timeout 150 bash tools/fresh.sh
timeout 250 bash tools/d.sh m:600,500 w:3 c:901,757 w:10 g:28,198,975,120 w:2 c:600,450 w:2 g:7,60,7,720 w:3 c:600,450 w:2 s:start
