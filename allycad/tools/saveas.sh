# run in the box: saveas.sh TYPE_Y FILENAME [VERSION_Y]  - AllyCAD Save As through the dialogs
# TYPE_Y: DRG 555, DWG 568, DXF 581, CEX 594. VERSION_Y (DWG/DXF only): R12 247, 13 289, 14 331, 2000 374, 2004 416, 2007 458
D="bash $HOME/work/allycad/scripts/d.sh"
$D - "c 180 73" "l WRITEANYFILE" "s 2" "c 586 537" "c 364 $1" "s 1" "c 450 509" "c 450 509" "k ctrl+a" "t $2" "k Return" "s 2" "c 43 75" "s 3"
[ -n "$3" ] && $D - "c 345 $3" "c 570 566" "s 2" "c 570 566" "s 5"
DISPLAY=:111 import -window root $HOME/work/allycad/shots/sv.png
