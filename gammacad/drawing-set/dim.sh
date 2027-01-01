#!/bin/bash
# dim.sh NAME CLICKS... - finish a dimension with the mouse on what is on screen, then save it through automation
cd ~/work/gammacad; export DISPLAY=:520; n=$1; shift
for p in $(scripts/mine 2>/dev/null); do kill -CONT $p; done
scripts/m "$@" w:1 k:Escape w:.5
printf '//// %s\nv.Redraw(); save("%s"); say(v.DxfOut(D+"%s.dxf"));\n' $n $n $n > gen/sv.js
bash run.sh gen/sv.js
