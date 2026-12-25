#!/bin/bash
# shoe.sh [FROM [TO]] - draws the corner shoe in KOMPAS by mouse and keys, one named step after another, and writes the times to shoe.tsv.
# Runs on the machine with the emulator. Millimetres are typed. x,y are screen pixels.
cd ~/tmp/kompas-learn; export DISPLAY=:601 PATH=$PWD/film:$PWD/tools:$PATH; X=~/tmp/cad-screen-2/boxes/kompas/pfx/drive_c/shoe
keep() { [ "$DEAD" ] || [ ! "$on" ] || { mkdir -p keep/$1; cp $X/corner-shoe.m3d keep/$1/; [ -f $X/corner-shoe.cdw ] && cp $X/corner-shoe.cdw keep/$1/; true; }; }
OUT=${OUT:-shoe}; FROM=$1; TO=$2; on=; [ "$FROM" ] || { on=1; : > $OUT.tsv; }
sx() { awk "BEGIN{printf \"%.0f\", 326.3+1.9013*$1}"; }; sy() { awk "BEGIN{printf \"%.0f\", 697.4-1.9013*$1}"; }
begin() { stop; sleep 1; go; }
S() { echo "$(sx $1),$(sy $2)"; }                     # a place on the sheet, seen whole
pt() { echo d:485,727 w:0.2 t:$1 k:Tab w:0.1 t:$2 k:Return w:0.5; }
re() { echo 13,543 w:0.8 d:175,727 w:0.2 t:$1 k:Tab w:0.1 t:$2 k:Return w:0.5 d:305,727 w:0.2 t:$3 k:Tab w:0.1 t:$4 k:Return w:0.8 k:Escape k:Escape w:0.4; }
ci() { echo 15,389 w:0.6 d:195,727 w:0.2 t:$1 k:Tab w:0.1 t:$2 k:Return w:0.4 d:480,727 w:0.2 t:$3 k:Return w:0.7 k:Escape k:Escape w:0.4; }
sketch="229,111 w:1.8"; make="45,723 w:1.5"; fit="151,60 w:0.6 200,506 w:1.2"; fits="218,60 w:0.6 290,248 w:1.2"; rebuild="218,60 w:0.8 m:290,270 w:1 290,270 w:2"
cut="408,60 w:0.6 440,150 w:0.8 625,151 w:1.3"
dist() { echo d:330,727 w:0.3 t:$1 k:Return w:0.8; }
name() { echo 450,540 w:0.2 k:End k:shift+Home w:0.2 "t:$1" w:0.3; }
st() {  # st NAME WORDS...
    local n=$1; shift; export STEP=$n; [ "$n" = "$FROM" ] && on=1; [ "$on" ] || return 0; [ "$DEAD" ] && return 0
    local a=$(date +%s.%N) q=(); for w in "$@"; do if [ "$w" = MAX ]; then [ ${#q[@]} -gt 0 ] && m "${q[@]}"; maxdoc >/dev/null; q=(); else q+=("$w"); fi; done
    [ ${#q[@]} -gt 0 ] && m "${q[@]}"
    awk "BEGIN{printf \"%s\t%.1f\n\", \"$n\", $(date +%s.%N)-$a}" >> $OUT.tsv
    shot z-$n 1026x792+0+0; [ "$(mine | wc -l)" -gt 3 ] || { echo "DEAD at $n"; DEAD=1; }
    [ "$n" = "$TO" ] && on=; return 0
}
openf() { echo k:ctrl+o w:1.6 d:306,$1 w:2.5; }        # 267 the sheet, 284 the part
hd="15,159 w:0.6"; level="576,727 w:0.4"; upright="598,727 w:0.4"
di() { echo $1 w:0.5 $2 w:0.6 $3 m:$4 w:0.4 $5 w:0.8; }  # two ends, how, on the way, place

st new        k:ctrl+n w:1.5 d:438,305 w:2.5 MAX
st plane      w:1 109,178 w:1 m:229,111 w:1.6 $sketch d:470,85 t:0.7 k:Return w:0.8
st outline    15,455 w:0.8 628,414 w:0.7 $(pt 100 0) $(pt 100 52) $(pt 52 52) $(pt 52 100) $(pt 0 100) $(pt 0 0) k:Escape k:Escape w:0.5
st pull       408,60 w:0.8 440,129 w:0.9 m:625,130 w:1 625,130 w:1.6
st middle     132,727 w:0.9 m:177,703 w:1 177,703 w:0.9 $(dist 52)
st solid      m:45,723 w:1.8 $make $fit
st socket1    428,460 w:0.8 $sketch $(re -20 -6 20 -46)
st socket1cut 408,60 w:0.8 440,150 w:0.9 m:625,151 w:1 625,151 w:1.3 $(dist 48) $make
st socket2    858,460 w:0.8 $sketch $(re 6 -20 46 20) $cut w:0.4 $make
st hole1      109,218 w:0.8 $sketch $(ci 0 -26 3.5)
st hole1cut   $cut $(dist 52) $make
st hole2      109,198 w:0.8 $sketch $(ci 26 0 3.5)
st hole2out   $cut w:0.5
st hole2back  132,727 w:0.9 m:188,659 w:1 188,659 w:1.2 $(dist 52) $make
st round      m:15,320 w:1.6 15,320 w:1.2 628,430 w:0.6 d:165,727 w:0.2 t:12 k:Return w:0.8 $make
st named      r:90,158 w:0.8 m:165,174 w:1 165,174 w:1 d:245,727 w:0.2 k:End k:shift+Home t:Corner k:space t:shoe w:0.4
st metal      647,483 w:1.2 393,308 w:0.7 393,340 w:0.9
st metal2     488,420 w:0.5 401,554 w:0.8 $make
st saved      k:ctrl+s w:1.8 $(name 'C:\shoe') k:Return w:1 $(name corner-shoe.m3d) k:Return w:1.8 k:Return w:1.5
keep 1-both-in-the-middle
st sheet      k:ctrl+n w:1.5 d:289,305 w:2.2 MAX $fits
st views      262,60 w:0.8 320,107 w:0.9 m:510,107 w:1 510,107 w:1.8 d:306,280 w:2.2
st which      356,727 w:1 507,394 w:0.8 d:545,554 w:0.2 t:25 k:Tab w:0.4 670,289 w:0.8
st hidden     215,757 w:1 m:441,727 w:1.2 441,727 w:1
st placed     m:480,310 w:0.4 $(S 87 206) w:2
st titleblock 354,85 w:0.5 480,595 w:0.5 722,697 w:1.5
st crossing   218,60 w:0.6 290,248 w:1.2 354,85 w:0.5 392,300 w:0.5 512,408 w:1.5
st back       218,60 w:0.6 290,248 w:1.2
st cutline    331,60 w:0.8 345,166 w:0.9 m:490,299 w:1 490,299 w:0.8 d:155,727 w:0.2 t:26 k:Tab w:0.1 t:101 k:Return w:0.8 d:155,727 w:0.2 t:26 k:Tab w:0.1 t:-1 k:Return w:0.8 m:420,300 w:0.4 420,300 w:1.3
st section    m:640,300 w:0.5 $(S 175 206) w:2 k:Escape w:0.4
# seen close: window 590,217 to 725,457 fills the view
Z() { awk "BEGIN{x=326.3+1.9013*$1; y=697.4-1.9013*$2; printf \"%.0f,%.0f\", 526+(x-657.5)*2.404, 413.5+(y-337)*2.404}"; }
zoom="354,85 w:0.5 590,217 w:0.5 725,457 w:1.3"; clean="218,60 w:0.6 290,292 w:1"
di() { echo m:$1 w:0.4 $1 w:0.4 m:$2 w:0.4 $2 w:0.5 $3 m:$4 w:0.4 $5 w:0.8; }  # two ends, how, on the way, place
st close1     $zoom
st first26    $hd 16,293 w:0.6 $(di "$(Z 201 156)" "$(Z 175 182)" "$level" "$(Z 190 148)" "$(Z 190 146)") k:Escape k:Escape
st saved2     k:ctrl+s w:1.8 $(name corner-shoe.cdw) k:Return w:1.8 k:Return w:1.5
keep 1-both-in-the-middle
st part1      $(openf 284) MAX
st low1       r:130,338 w:1.2 m:219,449 w:1 219,449 w:1.8
st low2       d:538,401 w:1 d:245,727 w:0.2 t:8 k:Return w:1 45,723 w:0.8 k:Escape
st low3       229,111 w:1.8 k:ctrl+s w:1.8
keep 2-one-moved
st crossed1   $(openf 267) MAX $fits
st rebuilt1   $rebuild
st close2     $zoom
st saved3     k:ctrl+s w:1.5
keep 2-one-moved
st part2      $(openf 284) MAX
st high1      r:130,318 w:1.2 m:219,429 w:1 219,429 w:1.8
st high2      d:628,311 w:1 d:195,727 w:0.2 t:-8 k:Return w:1 45,723 w:0.8 k:Escape
st high3      229,111 w:1.8 k:ctrl+s w:1.8
st crossed2   $(openf 267) MAX $fits
st rebuilt2   $rebuild
st close3     $zoom
st saved5     k:ctrl+s w:1.5
keep 3-both-moved-old-size
st gone26     $(Z 184 146) w:1 k:Delete w:1.2 218,60 w:0.8 m:290,292 w:0.8 290,292 w:1
st true18     $hd 16,293 w:0.6 $(di "$(Z 201 156)" "$(Z 183 182)" "$level" "$(Z 192 148)" "$(Z 192 146)")
st nine       $(di "$(Z 170.5 156)" "$(Z 179.5 182)" "$level" "$(Z 175 139)" "$(Z 175 137)")
st whole      k:Escape k:Escape $fits
st s40        16,293 w:0.6 $(di "$(S 155 256)" "$(S 195 256)" "$level" "$(S 175 232)" "$(S 175 230)")
st s52        $(di "$(S 149 156)" "$(S 201 156)" "$level" "$(S 175 126)" "$(S 175 124)")
st s100       $(di "$(S 37 156)" "$(S 37 256)" "$upright" "$(S 30 206)" "$(S 28 206)")
st s48        $(di "$(S 89 202)" "$(S 137 202)" "$level" "$(S 113 238)" "$(S 113 240)")
st s18        $(di "$(S 37 131)" "$(S 63 113)" "$upright" "$(S 30 122)" "$(S 28 122)")
st s26        $(di "$(S 37 79)" "$(S 63 113)" "$level" "$(S 50 72)" "$(S 50 70)") k:Escape k:Escape
st r12        16,333 w:0.6 $(S 92.5 211.5) w:0.6 m:$(S 92 221) w:0.4 m:$(S 89 220) w:0.8 $(S 89 220) w:0.8 k:Escape k:Escape
st note       262,60 w:0.6 320,158 w:0.9 m:487,159 w:1 487,159 w:1.8 "t:Both arms the same. Drill both holes 7, after casting" w:0.6
st note2      1016,64 w:1.2 k:Return w:1.8
st note3      262,60 w:0.6 320,158 w:0.8 505,181 w:1.2 dn:200,400 w:0.2 m:400,360 w:0.2 m:596,330 w:0.3 m:601,323 w:0.4 up:601,323 w:0.8 45,723 w:0.8 $clean
st saved4     k:ctrl+s w:1.5 $fits
keep 4-finished
