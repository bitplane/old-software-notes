#!/bin/bash
# imp.sh  reads each export back into a new part, one fresh start each
W=~/work/dynacadd-atari; cd $HOME/tmp/oldcad-data
run(){ tools/pause -r oc-film-dynacadd-atari; $W/tools/mybox TMO=900 AVI=$1.avi bash tools/x.sh "${@:2}"; tools/pause oc-film-dynacadd-atari; }
for s in "def 236,128 BELL.DEF" "dxf2 236,160 BELL2D.DXF" "dxf3 236,192 BELL3D.DXF" "c3d 222,224 BELL.3D2"; do
  set -- $s; tools/pause -r oc-film-dynacadd-atari; $W/tools/mybox bash tools/stop.sh all; $W/tools/mybox AVI=imp$1.avi bash tools/start.sh; tools/pause oc-film-dynacadd-atari
  run imp$1 home c:320,288 w:4 c:175,128 w:3 t:I$1 w:1 k:Return w:5 c:175,160 w:3 t:SHEET w:1 k:Return w:5 c:175,352 w:6 k:Alt_L+x w:4 c:$2 w:5 t:$3 w:1 k:Return w:8 s:i$1a
  case $1 in dxf*) run imp$1 k:Return w:3 s:i$1b;; esac
  run imp$1 w:90; run imp$1 k:F8 w:90; run imp$1 m:640,30 w:5 s:i$1
  echo done $1
done
