# txt.sh NAME HEIGHT ANGLE - new drawing with one TEXT "Test 123"; insertion point typed at the command line (2,3)
W=$(cd "$(dirname "$0")/.." && pwd); x=$W/s/x
$x "k Escape" "n NEW" "n C:/T/$1" "w 2" "n TEXT" "w 2" "t Test 123" "d 420 419" "k End shift+Home" "t $2" "d 420 443" "k End shift+Home" "t $3" "c 424 569" "w 2" "n 2,3" "w 1" "k Escape" "n SAVE" "w 2" "n SAVEAS" "n C:/T/$1.DXF" "w 2" "k Escape" "n CLOSE" "w 1.5"
