# tools/box timeout 120 bash o.sh 'c:\t\x.dxf' N   - File > Open in the running demo, file type N (0 CAD, 1 DGN, 2 DXF, 3 IGES), then View All
. "$(dirname "$0")/env.sh"; S=$(dirname "$0")
bash $S/drive.sh key ctrl+o sleep 3 click 437 531 sleep 1 click 200 $((548+13*$2)) sleep 1 dbl 190 330 type "$1" key Return sleep ${3:-5} key alt+v key a sleep 3
