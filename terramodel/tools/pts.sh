x=$HOME/work/terramodel/tools/x
for p in "1000,1000 10 P1" "1000,1100 12 P2" "1100,1000 14 P3" "1100,1100 11 P4" "1050,1050 18 TOP"; do set -- $p
 $x "c 113 727" "k ctrl+a" "t $1" "k Tab" "k ctrl+a" "t $2" "c 474 727" "k End" "k shift+Home" "k Delete" "t $3" "k Return" "w 1"
done
$x "s a_pts1" "k Escape" "w 1" "c 300 729" "t a" "k Return" "w 2" "s a_pts2"
