cd $HOME/work/cpc-cao-loriciels; . ./lib.sh
load() { S+=('SYS|6' '!Return|1' '!Return|1' '!Return|1' "=$1|2" '!Return|4' 'LOD|16' 'CCL0|4'); }
bash restart.sh
for n in SQUARE SQOPEN SQZ SQINK CIRCLE RING CELLS; do load B:$n; step 'EFF|3' 'SH3|14'; done
step 'CCL1|4' 'EFF|3' 'SH3|14'
run v "${S[@]}"
S=()
bash restart.sh disks/B.dsk disks/data.dsk highcao; cp shots/start.png shots/m2start.png
step 'HLP|8'; load B:SQZ; step 'EFF|3' 'SH3|14' 'SYS|8' '!Return|1' '!Return|1' '!Return|1' '!Return|4' 'EDT|4' '!BackSpace|4' '!space|3' '!Escape|3' 'EFF|3' 'POV|3' '1000|3' '30|3' '60|3' '600|6' 'EFF|3' 'SHP|12'
run w "${S[@]}"
