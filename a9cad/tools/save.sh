# save.sh NAME : zoom extents, File > Save As to C:\t\NAME.dwg and .dxf
cd ~/work/a9cad
one() { bash scripts/x.sh "k Escape" "c 32 38" "w 1" "c 68 116" "w 2" "c 208 249" "k Up Up Up $1 Return" "w 1" "d 170 221" "k End" "k BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace" "t C:\\t\\$2" "k Return" "w 2"; }
bash scripts/x.sh "k Escape" "c 332 66" "w 2" "m 600 500" "s d_$1"
one "" $1.dwg; one Down $1.dxf
