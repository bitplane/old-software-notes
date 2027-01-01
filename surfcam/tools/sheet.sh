# sheet.sh OUT NAME... - contact sheet of shots/d_NAME.png (drawing area)
cd ~/work/surfcam/shots; out=$1; shift; a=(); for n in "$@"; do a+=(-label $n "d_$n.png[914x700+110+65]"); done; montage "${a[@]}" -tile 4x -geometry 320x245+3+3 -pointsize 14 $out
