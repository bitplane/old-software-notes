cd $HOME/work/cpc-cao-loriciels; . ./lib.sh
bash restart.sh
step 'CCL0|3' 'ERA|3' 'CCL1|3' 'ERA|3' 'CCL2|3' 'ERA|3' 'CCL3|3' 'ERA|3' 'CCL4|3' 'ERA|3' 'CCL0|3' 'EFF|2' 'EDT|3'
node -200 -200 0; node 200 -200 0; node 200 200 0; node -200 200 0
step '!BackSpace|3' '!space|2' '=V|2' '=V|2' '=V|2' '=V|3' '!Escape|2'
save B:SQUARE
run c "${S[@]}"
S=()
step 'EDT|3' '!BackSpace|3' '!space|2' '!space|2' '=K|3' '!Escape|2'; save B:SQOPEN
step 'EDT|3' '!BackSpace|3' '!space|2' '!space|2' '=V|3' '!space|2' '=M|3' '-200|1' '200|1' '100|4' '!Escape|2'; save B:SQZ
run d "${S[@]}"
S=()
step 'ERA|3' 'EDT|3' '=C|3' '1|2' '0|2' '0|2' '0|2' '200|2' '0|2' '360|2' '45|3' '=O|8' '!BackSpace|3' '!Escape|2'; save B:CIRCLE
run e "${S[@]}"
