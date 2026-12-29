W=$(cd "$(dirname "$0")/.." && pwd); x=$W/s/x
for f in "$@"; do $x "k Escape" "n OPEN" "n C:/T/$f.FLX" "w 2" "n SAVEAS" "n C:/T/$f.DXF" "w 2" "k Escape" "n CLOSE" "w 1.5"; done
