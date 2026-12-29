# drawing helpers (points in mm, hotkey popups, prompt crops); source inside the box
W=$HOME/work/malz-kassner-cad-5
T=~/oldcad-data/programs/malz-kassner-cad-5/new/notes/tools
. $T/env.sh
x() { bash $T/x "$@"; }
p() { import -window root -crop 815x20+461+850 $W/shots/p/$1.png; }      # status line (prompt)
s() { import -window root -crop ${2:-900x820+0+44} $W/shots/$1.png; }    # drawing area
sheet() { out=$1; shift; (cd $W/shots/p && montage -label %t -pointsize 12 "$@" -tile 1x -geometry +0+1 $W/shots/$out.png); }
sx() { echo $(( 401 + ($1*2590+500)/1000 )); }; sy() { echo $(( 840 - ($1*2590+500)/1000 )); }
C() { x "c $(sx $1) $(sy $2)" "w ${4:-1}"; [ -n "$3" ] && p $3; }          # click at mm point X Y, then keep the prompt as $3
R() { x "r $(sx ${1:-100}) $(sy ${2:-200})" "w 1"; }                      # right click
M() { x "m $(sx $1) $(sy $2)"; }
K() { x "m 455 789" "k $1" "w 1.5" "k $2" "w 2"; [ -n "$3" ] && p $3; }    # hotkey popup: K letter entry [shot]
U() { x "k ctrl+z" "w 2"; }
pg() { x "k Escape"; M 200 290; sleep 1; s $1 ${2:-560x800+395+55}; }   # picture of the page
clr() { x "k Escape" "k Delete" "w 1" "k shift+q" "w 2"; }
both() { sheet p$1 $(cd $W/shots/p; ls -tr $2*.png); }
OKc() { if xdotool search --onlyvisible --name "Choose Object" >/dev/null 2>&1; then x "k Return" "w 2"; echo box:$1 >> $W/shots/boxes.txt; else echo nobox:$1 >> $W/shots/boxes.txt; fi; }
N() { x "k Escape" "c $1 11" "w 1.5" "c $1 $2" "w 1.5"; [ -n "$3" ] && x "k $3" "w 2"; [ -n "$4" ] && p $4; }   # menubar-x item-y [key in submenu] [shot]
dlg() { s $1 500x420+390+240; }
dl() { s $1 640x620+320+130; }
rect() { C $1 $2; C $3 $4; }
sel() { C $1 $2 "" 1.5; }
