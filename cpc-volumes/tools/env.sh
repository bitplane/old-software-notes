W=$HOME/work/cpc-volumes; cd $W
D=152; . $W/kit/cpc-drive.sh
fast() { xdotool keydown Shift_L; sleep .12; xdotool keydown $1; sleep .12; xdotool keyup $1; sleep .55; xdotool keyup Shift_L; sleep .4; }
slow() { xdotool keydown $1; sleep .12; xdotool keyup $1; sleep .5; }
CX=10 CY=30
rep() { local n=$1 i; shift; for ((i=0;i<n;i++)); do "$@"; done; }
# to X Y : move the cursor (CX,CY kept in this shell). X in 1 or 10 steps, Y in 2 or 20.
to() { local dx=$(($1-CX)) dy=$(($2-CY)) k=Right v=Up; ((dx<0)) && { k=Left; dx=$((-dx)); }; ((dy<0)) && { v=Down; dy=$((-dy)); }
  rep $((dx/10)) fast $k; rep $((dx%10)) slow $k; rep $((dy/20)) fast $v; rep $(((dy%20)/2)) slow $v; CX=$1 CY=$2; }
pt() { to $1 $2; tap space; sleep 1; }
ans() { typ "$1"; sleep .3; tap Return; sleep ${2:-2}; }
