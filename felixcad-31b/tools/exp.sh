# exp.sh NAME DOWNS  - with a drawing open and FILEDIA 1: Save As, type number DOWNS below FLX 3.0
W=$(cd "$(dirname "$0")/.." && pwd); x=$W/s/x
$x "k Escape" "n SAVEAS" "w 2" "c 450 422" "k End shift+Home Delete" "t C:\\T\\$1" "c 610 452" "w 0.5"
[ $2 -gt 0 ] && for i in $(seq $2); do $x "k Down"; done
$x "k Return" "w 0.5" "s exp-$1" "c 673 424" "w 3"
