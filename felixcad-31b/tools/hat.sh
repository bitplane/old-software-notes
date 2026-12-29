# hat.sh NAME ANGLE  - rectangle 2,2-7,5 hatched ANSI31
W=$(cd "$(dirname "$0")/.." && pwd); x=$W/s/x
$x "k Escape" "n NEW" "n C:/T/$1" "w 2" "n RECTANGLE" "n 2,2" "n 7,5" "w 1" "k Escape" "n HATCH" "w 1" "n 2,3" "w 1" "n" "w 2" "d 640 331" "k End shift+Home" "t $2" "c 672 245" "w 3" "k Escape" "n SAVE" "w 2" "n CLOSE" "w 1"
