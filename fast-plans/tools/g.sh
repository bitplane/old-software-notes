# drawing helpers, sourced by step files after lib.sh
P="$W/wineprefix/drive_c/Fast Plans61"
new(){ k Escape Escape; c 14 11; c 60 30; k Return; t "${1//-/}"; c 462 411; c 462 455; k Return; sleep 0.5; k Escape; NAME=$1; }
done_(){ k Escape; shot $NAME; cp "$D/${NAME//-/}.DB0" $W/out/$NAME.DB0; echo "== $NAME"; tr -d '\r' < $W/out/$NAME.DB0 | awk 'NR==1{print} /^32000$/{s=1} s==0 && NR>1{print} s==1{n++; if(n>8){s=0;n=0}}'; }
at(){ mv_ $1 $2; k Return; sleep 0.3; }
go_(){ k $1; t $2; k Return; sleep 0.6; }
line(){ TOOL 30; at ${3:-300} ${4:-300}; go_ $1 $2; k Escape; }
colour(){ TOOL 208; c $1 $2; c 98 372; }   # red 72 144, blue 176 190, black 72 236
style(){ TOOL 224; c 478 $1; c 442 482; }   # 342 thin, 362 thick, 384 dashed, 404 dotted, 424 dotdash
circle(){ TOOL 80; at $1 $2; t $3; k Return; sleep 0.6; k Escape; }
arc(){ TOOL 64; at $1 $2; at $3 $4; t $5; k Return; sleep 0.6; k Escape; }
ellipse(){ TOOL 96; drag $1 $2 $3 $4; k Escape; }
rect(){ TOOL 130; at $1 $2; go_ Right $3; go_ Down $4; k Escape; }
