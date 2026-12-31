# redo.sh - redraw the two layer drawings, then open each picture-less drawing after its own restart.
. "$(dirname "$0")/env.sh"; cd $W
for p in lineheavy:354 linehidden:234; do n=${p%:*}; y=${p#*:}; timeout 100 bash tools/fresh.sh
 P=draw bash tools/d.sh c:901,757 w:5 g:28,198,975,120 w:1 c:600,450 w:1 g:7,60,7,710 w:1 c:600,450 c:642,719 w:1.5 c:720,$y w:1 c:23,85 w:1 c:200,250 c:450,250 w:1 SAVE:$n; done
for n in line lineheavy linehidden poly rect rectgrp textital; do timeout 100 bash tools/fresh.sh; P=reopen bash tools/d.sh $n; done
cd shots && montage -label %t -tile 4x -geometry 400x312+3+3 open-{line,lineheavy,linehidden,poly,rect,rectgrp,textital}.png ../shots/redo-sheet.png
cd $W; python3 -I ~/oldcad-data/programs/risccad-8/new/notes/tools/riscad.py rpc4/hostfs/D/*,020 > reader.txt
