# walls: wnew NAME TYPE_Y [SECONDARY_Y]
source $W/scripts/g.sh
wnew(){ k Escape Escape; c 14 11; c 60 30; k Return; t "${1//-/}"; k Return; sleep 0.5; c 434 $2; k Return; sleep 0.5; [ -n "$3" ] && c 468 $3; k Return; sleep 0.5; mv_ 250 250; k Return; sleep 0.5; NAME=$1; }
save_(){ k Escape Escape; shot $NAME; cp "$D/${F:-${NAME//-/}}.DB0" $W/out/$NAME.DB0; echo "== $NAME"; tr -d '\r' < $W/out/$NAME.DB0 | awk 'NR==1{print} /^32000$/{s=1} s==0 && NR>1{print} s==1{n++; if(n>8){s=0;n=0}}' | cut -c1-110 | head -${1:-14}; }
box(){ wall Right 8000; wall Down 5000; wall Left 8000; wall Up 5000; }
# internal wall of width $1 starting at screen x y, then DIR LEN
iwall(){ k Escape Escape; WALL 98; sleep 0.6; t $1; k Return; sleep 0.5; mv_ $2 $3; k Return; sleep 0.4; wall $4 $5; [ -n "$6" ] && { k plus; sleep 0.5; }; k Escape; }
dim(){ c 368 11; c 420 30; sleep 0.8; mv_ $1 $2; k Return; sleep 0.5; mv_ $3 $4; k Return; sleep 1; [ -n "$5" ] && t "$5"; k Return; sleep 0.8; k Escape; }
# fixed room: name, width, height, optional radio y
froom(){ c 368 11; c 420 62; sleep 0.8; c 360 300; sleep 0.8; k Return; sleep 1; t "$1"; k Tab; t $2; k Tab; t $3; [ -n "$4" ] && c 424 $4; k Return; sleep 1.2; k Escape; }
# window: width height x y [extra click x y]
win(){ c 368 11; c 420 78; sleep 1; t $1; k Tab; t $2; [ -n "$5" ] && c $5 $6; k Return; sleep 1; mv_ $3 $4; k Return; sleep 1.2; k Escape; }
# place our "test block" (2nd name in Miscellaneous) with its top-left corner at x y; $3=rot -> right click, default angle
sym(){ c 482 11; c 520 98; sleep 0.8; c 426 339; c 426 468; sleep 0.8; c 72 574; c $1 $2; [ "$3" = rot ] && { c $1 $2 3; sleep 0.8; [ -n "$4" ] && t $4; k Return; sleep 0.8; }; mv_ $(($1+2)) $2; k Return; sleep 1; k Escape; }
