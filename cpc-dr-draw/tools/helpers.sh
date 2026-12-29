W=$HOME/work/cpc-dr-draw/w2; cd $W; D=169; . $W/kit/cpc-drive.sh
key_() { xdotool keydown $1; sleep .15; xdotool keyup $1; sleep .25; }
mv_() { local i; for ((i=0;i<${1#-};i++)); do if [ ${1:0:1} = - ]; then key_ Left; else key_ Right; fi; done; for ((i=0;i<${2#-};i++)); do if [ ${2:0:1} = - ]; then key_ Up; else key_ Down; fi; done; sleep .7; }
. scripts/pos.sh
sel() { tap space; sleep ${1:-4}; }
dn() { tap Return; sleep ${1:-10}; }
s() { shot shots/$1.png; }
# pk X Y [wait] : move there and PICK
pk() { at $1 $2; sel ${3:-4}; }
sheet() { local out=$1; shift; local f=(); for n; do f+=(-label $n shots/$n.png); done; montage "${f[@]}" -tile 2x -geometry 576x405+3+3 $out; }
