cd $HOME/work/cpc-cao-loriciels; . ./lib.sh
name() { S+=('SYS|4' '!Return|.7' '!Return|.7' '!Return|.7' "=$1|1" '!Return|3'); }
load() { name "$1"; S+=('LOD|14' 'CCL0|3'); }
load B:SQUARE; step 'EDT|3' '!BackSpace|3' '=M|3' '-200|1' '-200|1' '100|4' '!Escape|2'; save B:SQZ
load B:SQUARE; step 'INK1|3' 'EDT|3' '!BackSpace|3' '!Escape|2'; save B:SQINK
step 'ERA|3' 'EDT|3' '=C|3' '=1|2' '0|2' '0|2' '0|2' '200|2' '0|2' '360|2' '45|3' '=O|10' '!BackSpace|3' '!Escape|2'; save B:CIRCLE
step 'CCL1|3' 'ERA|3' 'EDT|3'; node -100 -100 0; node 100 -100 0; node 0 150 0
step '!BackSpace|3' '!space|2' '=V|2' '=V|2' '=V|3' '!Escape|2'; save B:CELLS
run f "${S[@]}"
