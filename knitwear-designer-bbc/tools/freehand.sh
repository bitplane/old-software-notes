#!/bin/bash
# freehand.sh TAG : one Freehand Style garment (cm, 3 sts, 4 rows, mirrored), edit step with one inserted point
. "$(dirname "$0")/env.sh"
S=$(dirname "$0"); tag=$1; mkdir -p $W/made; cp $W/unpack/knit.ssd $W/k_$tag.ssd
bash $S/stop.sh; bash $S/start.sh nova33k 5 k_$tag.ssd -printfilebin $W/made/$tag.print >/dev/null 2>&1
k(){ bash $S/k.sh "$@"; }
hold(){ xdotool keydown $1; sleep $2; xdotool keyup $1; sleep 1; }
scroll(){ xdotool keydown Shift_L; sleep $1; xdotool keyup Shift_L; sleep 1; }
ret(){ k k:Return s:2; }
piece(){ hold Left 3; k p:${tag}_$1_base; ret; hold Up 1; ret; hold Up 4; ret; k t:n s:1; hold Up 1; hold Right 0.6; ret; k t:n s:1; hold Up 2; hold Right 3; ret; k t:n s:1 p:${tag}_$1_shape t:n s:1 t:y s:4; }
k t:"*EXEC !BOOT" k:Return s:5 t:n s:3 k:Down s:0.5 k:Down s:0.5 k:Down s:0.5 k:Return s:4 t:c s:1 t:3 k:Return s:1 t:4 k:Return s:1 t:y s:4
piece back
scroll 40; k p:${tag}_back k:space s:4 p:${tag}_editfront
k t:i s:1; hold Left 0.5; k t:n s:1; k k:Return s:2 p:${tag}_edited t:y s:4
scroll 40; k p:${tag}_front k:space s:4
sleep 8; piece sleeve
k p:${tag}_saved
python3 -I $S/ssd.py get $W/k_$tag.ssd $W/made/$tag.files >/dev/null
cp $W/made/$tag.files/F.PATTERN $W/made/$tag.pattern; ls -l $W/made/$tag.pattern | awk '{print $5}'
