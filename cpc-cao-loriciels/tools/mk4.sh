cd $HOME/work/cpc-cao-loriciels; . ./lib.sh
name() { S+=('SYS|4' '!Return|.7' '!Return|.7' '!Return|.7' "=$1|1" '!Return|3'); }
load() { name "$1"; S+=('LOD|14' 'CCL0|3'); }
sp() { local i; for ((i=0;i<$1;i++)); do S+=('!space|1.3'); done; }
load B:CIRCLE; step 'EDT|3' '!BackSpace|3' '!space|2' '=V|1.5' '=V|1.5' '=V|1.5' '=V|1.5' '=V|1.5' '=V|1.5' '=V|1.5' '=V|1.5' '!Escape|2'; save B:RING
load B:SQUARE; step 'EDT|3' '!BackSpace|3' '=W|2' '^Right:3|1' '^Up:2.5|2' '=W|6' '!Escape|2'; save B:SQWIN
step 'CCL1|3' 'ERA|3' 'CCL0|3' 'ERA|3' 'EDT|3'; node 0.5 -0.25 1000; node 1.5 32000 -0.001; node 100000 0.1 -7; step '!Escape|2'; save B:NUMBERS
run g "${S[@]}"
S=()
step 'ERA|3' 'EDT|3'
node -100 -100 -100; node 100 -100 -100; node 100 100 -100; node -100 100 -100
node -100 100 100; node 100 100 100; node 100 -100 100; node -100 -100 100
step '!Escape|2' 'POV|2' '1000|1.5' '30|1.5' '60|1.5' '600|5' 'EFF|2' 'SHP|8' 'EDT|3' '!BackSpace|4' '!space|1.5' '=V|1.5' '=V|1.5' '=V|1.5' '=V|1.5' '=V|1.5' '=V|1.5' '=V|1.5' '=V|2'
sp 7; step '=A|2'; sp 3; step '=P|2' '=V|2'
sp 6; step '=A|2'; sp 5; step '=P|2' '=V|2'
sp 6; step '=A|2'; sp 3; step '=P|2' '=V|2'
sp 6; step '=A|2'; sp 5; step '=P|2' '=V|2'
step '!Escape|2' 'EFF|2' 'SHP|8' 'EFF|2' 'SH3|12'; save B:CUBE
run h "${S[@]}"
