# inside tools/box, ME10 running: makes the first 23 test drawings (the later five: see ../../testdata/README.md)
T=$(cd "$(dirname "$0")" && pwd); . $T/env.sh
export ME_PAUSE=0.4
mk(){ n=$1; x=$2; shift 2
  args=('END' 'DELETE ALL CONFIRM' 'END' 'WHITE' 'SOLID' "$@" 'END' "STORE MI ALL \"C:\\work\\${n}p.mi\"" "STORE ALL \"C:\\work\\${n}c.mi\"" 'END')
  for f in $x; do k=${f^^}; [ $k = IGS ] && k=IGES; args+=("STORE $k ALL \"C:\\work\\$n.$f\"" 'END'); done
  bash $T/cmd.sh td_$n "${args[@]}" >/dev/null; }
bash $T/cmd.sh td_0 'END' 'WINDOW TWO_PTS -10,-10 130,90' 'END' >/dev/null
mk line1 "dxf dwg igs" 'LINE TWO_PTS 10,10 90,60'
mk line2 "" 'LINE TWO_PTS 10,10 90,50'
mk linred "" 'RED' 'LINE TWO_PTS 10,10 90,60'
mk lindsh "" 'DASHED' 'LINE TWO_PTS 10,10 90,60'
mk rect1 "" 'LINE RECTANGLE 10,10 70,50'
mk circ1 "dxf dwg igs" 'CIRCLE CENTER 50,40 70,40'
mk circ2 "" 'CIRCLE CENTER 50,40 80,40'
mk arc1 "dxf dwg igs" 'ARC CEN_BEG_END 50,40 70,40 50,60'
mk arc2 "" 'ARC CEN_BEG_END 50,40 50,60 70,40'
mk point1 "dxf" 'POINT 20,20 40,30 60,50'
mk cline1 "dxf" 'C_LINE HORIZONTAL 0,30' 'C_LINE VERTICAL 40,0' 'C_LINE TWO_PTS 0,0 80,60' 'END' 'C_CIRCLE CENTER 40,30 60,30'
mk fill1 "dxf" 'LINE RECTANGLE 10,10 70,50' 'END' 'FILLET 10 70,50'
mk cham1 "" 'LINE RECTANGLE 10,10 70,50' 'END' 'CHAMFER VERTEX 10 70,50'
mk ellip1 "dxf dwg igs" 'Ell_car 50,40 0 30 15'
mk ellip2 "" 'Ell_car 50,40 30 30 15'
mk spl1 "dxf dwg igs" 'SPLINE NATURAL 10,10 30,50 50,10 70,50 END'
mk spl2 "" 'SPLINE CYCLIC 20,30 40,60 70,30 40,10 END'
mk parab1 "" 'Par_cf 40,20 40,30'
mk hyper1 "" 'Hyp_cfp 40,30 55,30 70,60'
mk cenln1 "dxf" 'CIRCLE CENTER 50,40 70,40' 'END' 'CENTERLINE 70,40'
mk hatch1 "dxf dwg igs" 'LINE RECTANGLE 10,10 70,50' 'END' 'HATCH AUTO 20,20'
mk colour1 "dxf dwg" 'LINE TWO_PTS 10,70 90,70' 'END' 'RED' 'LINE TWO_PTS 10,60 90,60' 'END' 'YELLOW' 'LINE TWO_PTS 10,50 90,50' 'END' 'GREEN' 'LINE TWO_PTS 10,40 90,40' 'END' 'CYAN' 'LINE TWO_PTS 10,30 90,30' 'END' 'BLUE' 'LINE TWO_PTS 10,20 90,20' 'END' 'MAGENTA' 'LINE TWO_PTS 10,10 90,10' 'END' 'BLACK' 'LINE TWO_PTS 10,0 90,0'
mk ltype1 "dxf dwg" 'LINE TWO_PTS 10,70 90,70' 'END' 'DASHED' 'LINE TWO_PTS 10,60 90,60' 'END' 'LONG_DASHED' 'LINE TWO_PTS 10,50 90,50' 'END' 'DOT_CENTER' 'LINE TWO_PTS 10,40 90,40' 'END' 'DASH_CENTER' 'LINE TWO_PTS 10,30 90,30' 'END' 'PHANTOM' 'LINE TWO_PTS 10,20 90,20' 'END' 'CENTER_DASH_DASH' 'LINE TWO_PTS 10,10 90,10' 'END' 'DOTTED' 'LINE TWO_PTS 10,0 90,0'
