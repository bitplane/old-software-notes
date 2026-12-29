# sourced by step scripts, inside the box
W=$HOME/work/myhouse; export DISPLAY=:114; S=$W/shots
d(){ bash $W/scripts/d.sh "$@" >/dev/null; }
win(){ xdotool search --onlyvisible --name . getwindowname %@ 2>/dev/null | tr '\n' '|'; echo; }
esc(){ d x k:Escape k:Escape k:Escape k:Escape; }
conc(){ d x c:133,40 s:2 c:154,$1 s:3; }                       # Conception menu item at height $1
csub(){ d x c:133,40 s:2 m:154,$1 s:1.5 m:$2,$1 s:.5 c:$2,$3 s:3; }  # Conception item with submenu
c3(){ d x c:133,40 s:2 m:154,$1 s:1.5 m:$2,$1 s:1.5 m:$3,$1 s:.5 m:$3,$4 s:.5 c:$3,$4 s:3; }  # three levels: parent y, level2 x, level3 x, y
sheet(){ n=$1; shift; (cd $S; montage -label %t "$@" -geometry 700x525+2+2 -tile 2x $n.png); }
cot(){ d x c:133,40 s:2 m:154,518 s:1.5 m:356,518 s:.7 m:356,$1 s:1.5 m:$2,$1 s:.7 m:$2,$3 s:.5 c:$2,$3 s:3; }  # dimension menu: level2 y, level3 x, y
imp(){ d x k:Escape c:600,620 k:ctrl+a s:2 k:Delete s:3 k:ctrl+d s:3; d x c:26,40 s:2 c:74,286 s:6 "t:e:\\$1.dxf" s:1 k:Return s:12; d $1a; d x k:Return s:6; d $1b; d x k:Return s:3 c:600,620 s:4 k:Escape k:ctrl+d s:4; d $1c; }
closeall(){ for n in $(xdotool search --onlyvisible --name . 2>/dev/null); do t=$(xdotool getwindowname $n 2>/dev/null); case "$t" in myHouse|myh3d|Biblio*|Projet:*|"") ;; *) xdotool windowactivate --sync $n 2>/dev/null; xdotool key alt+F4; sleep 2;; esac; done; }
g(){ sleep $2; import -window root -resize ${3:-50%} $S/$1.png; }
mm(){ d x c:$1,40 s:2 c:$2,$3 s:4; }
sh4(){ n=$1; shift; (cd $S; montage -label %t "$@" -geometry +3+3 -tile ${T:-2}x $n.png); }
