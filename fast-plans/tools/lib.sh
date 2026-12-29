export DISPLAY=:119; W=$(dirname "$(dirname "$(readlink -f "${BASH_SOURCE[0]}")")")
k(){ for a in "$@"; do xdotool key $a; sleep 0.35; done; }
t(){ xdotool type --delay 60 -- "$1"; sleep 0.4; }
c(){ xdotool mousemove $1 $2; sleep 0.25; xdotool click ${3:-1}; sleep 0.8; }
mv_(){ xdotool mousemove $1 $2; sleep 0.4; }
shot(){ sleep 0.7; import -window root -crop 1024x740+0+0 +repage $W/shots/$1.png; }
sheet(){ o=$1; shift; (cd $W/shots; montage -label %t "${@/%/.png}" -tile 2x -geometry 512x370+3+3 $o.png); }
FILE(){ c 14 11; c 60 $1; }; VIEW(){ c 51 11; c 90 $1; }; EDIT(){ c 128 11; c 160 $1; }; WALL(){ c 221 11; c 260 $1; }
ROOM(){ c 304 11; c 340 $1; }; OTHER(){ c 368 11; c 390 $1; }; CUST(){ c 421 11; c 450 $1; }; LIB(){ c 482 11; c 510 $1; }; ZOOM(){ c 92 11; c 110 $1; }; TOOL(){ c 164 11; c 200 $1; }
# wall DIRECTION LENGTH
wall(){ k $1; t $2; k Return; sleep 0.6; }
# newd NAME : new metric external-wall drawing, solid brick 230, secondary lines below
newd(){ k Escape; c 14 11; c 60 30; k Return; t "$1"; k Return; c 436 348; k Return; k Return; mv_ 200 200; k Return; }
D="$W/wineprefix/drive_c/Fast Plans61/dwgs"
# opend NAME : File > Open a drawing in dwgs
opend(){ k Escape; c 14 11; c 60 46; t "$1.DB0"; k Return; sleep 1; }
drag(){ xdotool mousemove $1 $2; sleep 0.3; xdotool mousedown 1; sleep 0.4; xdotool mousemove $(( ($1+$3)/2 )) $(( ($2+$4)/2 )); sleep 0.3; xdotool mousemove $3 $4; sleep 0.4; xdotool mouseup 1; sleep 0.8; }
# fresh NAME : copy of the empty 8000x5000 plan, opened
fresh(){ k Return Escape; cp $W/keep/base-8x5-solid230.DB0 "$D/$1.DB0"; opend $1; }
keepf(){ cp "$D/$1.DB0" $W/keep/$1.DB0; }
