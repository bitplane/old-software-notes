x=$HOME/work/terramodel/tools/x; T=$HOME/work/terramodel/tools
$x "c 246 304" "w 1" "t LAYER2" "k Return" "w 1" "s u_layer"
$x "k Return" "w 1" "c 300 729" "t ci" "k Return" "w 1" "t 1080,1020" "k Tab" "t 10" "k Return" "w 1" "k Escape" "w 1" "s u_two"
$x "c 34 41" "w 1" "c 69 95" "w 2"
bash $T/dxf.sh shapes.dxf
bash $T/dxf.sh shapes.dwg 272
$x "s u_after"
