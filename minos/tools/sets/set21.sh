#!/bin/bash
# set21 - IGES from a drawing in centimetres; unit back to millimetres; the same drawing opened there; a mesh again
cd ~/tmp/minos-learn; W=boxes/free/pfx/drive_c/work; export BOX=free PATH=$HOME/tmp/minos-learn/tools:$PATH
fresh; m f:TOP w:.4 rest:unit-cm w:1 z f:TOP w:.5 "f:>IGS" w:.5 T:30,10 k:Return w:.4 k:Return w:1 t:unit-cm w:.3 k:Return w:1.5
fresh; m z f:FILE w:.5 82,152 w:.8 1000,300 w:.6 row:7 w:.4 row:7 w:.4 row:7 w:.4 row:7 w:.4 row:7 w:.6 shot:zl2 k:Return w:1
fresh; m z f:FILE w:.5 82,152 w:.8 1000,300 w:.6 shot:zl0 k:Escape z rest:unit-cm w:1 z f:TOP w:.5 shot:zl1 z saveall:unit-cm-saved-in-mm; ls -l $W/unit*
fresh; m rest:surface-revolve w:1 z f:TOP w:.5 f:MESH T:-5,0 k:Return w:.4 z; mv $W/surface-meshed.ids keep/old/surface-meshed-cm.ids; m saveall:surface-meshed
nap
