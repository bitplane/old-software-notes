#!/bin/bash
# make.sh TAG STYLE(0 raglan,1 square,2 drop) UNIT(c/i) STS ROWS CHEST RIB ARM NECK NECKKEYS WRIST [PRINT]
# fresh disc, one whole garment with Save=Y, the saved file copied to made/TAG.pattern; shots TAG_back/front/sleeve.png
# PRINT=y answers yes to printouts and Epson; printer bytes go to made/TAG.print
. "$(dirname "$0")/env.sh"
S=$(dirname "$0"); tag=$1 st=$2 u=$3 sts=$4 rows=$5 chest=$6 rib=$7 arm=$8 neck=$9 keys=${10} wrist=${11} pr=${12:-n}
mkdir -p $W/made; cp $W/unpack/knit.ssd $W/k_$tag.ssd
bash $S/stop.sh; bash $S/start.sh nova33k 5 k_$tag.ssd -printfilebin $W/made/$tag.print >/dev/null 2>&1
k(){ bash $S/k.sh "$@"; }
scroll(){ xdotool keydown Shift_L; sleep $1; xdotool keyup Shift_L; sleep 1; }
k t:"*EXEC !BOOT" k:Return s:5
if [ $pr = y ]; then k t:y s:3 t:y s:3 p:${tag}_menu; else k t:n s:3; fi
for i in $(seq 1 $st); do k k:Down s:0.5; done
k k:Return s:3 t:$u s:1 t:$sts k:Return s:1 t:$rows k:Return s:1 t:y s:4 t:$chest k:Return s:1 t:$rib k:Return s:1 t:$arm k:Return s:1 t:$neck k:Return s:4
[ $pr = y ] && k t:y s:2
scroll ${T:-40}; k p:${tag}_back k:space s:4 t:"$keys" s:1 k:Return s:4
[ $pr = y ] && k t:y s:2
scroll ${T:-40}; k p:${tag}_front k:space s:3 t:$wrist k:Return s:5
[ $pr = y ] && k t:y s:2
scroll ${T:-40}; k p:${tag}_sleeve k:space s:3
[ $pr = y ] && k t:y s:2
scroll 4; k p:${tag}_rib k:space s:3 p:${tag}_end
python3 -I $S/ssd.py get $W/k_$tag.ssd $W/made/$tag.files >/dev/null
cp $W/made/$tag.files/F.PATTERN $W/made/$tag.pattern; ls -l $W/made/$tag.pattern | awk '{print $5}'
