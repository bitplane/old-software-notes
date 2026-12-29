x=$HOME/work/terramodel/tools/x; T=$HOME/work/terramodel/tools
$x "c 355 727" "w 1"; bash $T/dxf.sh points.dxf
bash $T/new.sh shapes
# two polylines fix the extents, then zoom all
$x "c 300 729" "t pl" "k Return" "w 1" "t 1000,1000" "k Return" "w 1" "t 1000,1100" "k Return" "w 1" "t 1100,1100" "k Return" "w 1" "s s_pl" "k Escape" "w 1" "c 300 729" "t a" "k Return" "w 1"
$x "c 300 729" "t ci" "k Return" "w 1" "s s_ci0" "t 1060,1030" "k Tab" "t 20" "k Return" "w 1" "s s_ci1" "k Escape" "w 1"
$x "c 300 729" "t arc" "k Return" "w 1" "s s_arc0" "k Escape" "w 1"
$x "c 300 729" "t st" "k Return" "w 1" "s s_st0" "k Escape" "w 1" "s s_end"
