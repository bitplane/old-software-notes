# dxf.sh FILE.dxf|dwg [versionrow-y] : AutoCAD export of everything (no objects picked)
x=$HOME/work/terramodel/tools/x
$x "c 34 41" "w 1" "c 58 232" "w 1" "c 344 394" "w 5" "c 305 85" "k ctrl+a" "k Delete" "t C:\\d\\$1"
[ -n "$2" ] && $x "c 414 201" "w 1" "c 362 $2" "w 1"
$x "c 423 281" "w 1" "c 423 281" "w 1" "c 423 281" "w 2"
bash $HOME/work/terramodel/tools/pick.sh
$x "c 423 281" "w 2" "s d_sel" "c 423 281" "w 4" "s d_done" "c 423 281" "w 2"
