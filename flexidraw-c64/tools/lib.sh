S=${FLEXW:-$HOME/work/flexidraw-c64}/scripts
v(){ bash $S/dv.sh "$@"; }
clear_(){ bash $S/sk.sh Home; sleep .6; }
filer(){ bash $S/sk.sh F7; sleep 3; }
save(){ filer; v k:1 w:2 t:$1 k:Return w:3 warp w:4 warp w:2 s:ok_$1 k:space w:1.5 k:7 w:2; }
load(){ filer; v k:2 w:2 t:$1 k:Return w:3 warp w:4 warp w:2 s:ok_$1 k:space w:1.5 k:7 w:2; }
two(){ v P:$1:$2 k:End w:.5 P:$3:$4; }   # leaves set B open, cross at $1,$2, arrow at $3,$4
