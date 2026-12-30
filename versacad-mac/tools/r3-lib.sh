# lib.sh: shared helpers for explore round 2 (source inside tools/box)
J=$HOME/work/versacad-mac; export DISPLAY=:386; SH=$J/r3/shots; mkdir -p $SH
ours() { ps -eo pid=,sess= | awk -v s=$(cat $J/emu/b2.pid) '$2==s{print $1}'; }
resume() { kill -CONT $(ours) 2>/dev/null; sleep 0.5; W=$(xdotool search --name "Basilisk II" 2>/dev/null | tail -1); [ -n "$W" ] && xdotool windowactivate $W 2>/dev/null; sleep 0.3; }
pause() { kill -STOP $(ours) 2>/dev/null; }
mv_() { xdotool mousemove $1 $2; sleep 0.3; }
c() { mv_ $1 $2; xdotool mousedown 1; sleep 0.25; xdotool mouseup 1; sleep 0.6; }        # click x y
dc() { mv_ $1 $2; for i in 1 2; do xdotool mousedown 1; sleep 0.08; xdotool mouseup 1; sleep 0.08; done; sleep 0.8; }
drag() { mv_ $1 $2; xdotool mousedown 1; sleep 0.3; mv_ $(( ($1+$3)/2 )) $(( ($2+$4)/2 )); mv_ $3 $4; xdotool mouseup 1; sleep 0.8; }
hold() { mv_ $1 $2; xdotool mousedown 1; sleep 0.6; }                                     # press and keep (menus)
rel() { mv_ $1 $2; xdotool mouseup 1; sleep 0.8; }
k() { xdotool key --delay 120 "$@"; sleep 0.5; }
t() { xdotool type --delay 120 -- "$1"; sleep 0.5; }
cmd() { xdotool keydown Alt_L; sleep 0.2; xdotool key $1; sleep 0.2; xdotool keyup Alt_L; sleep 0.8; }
# S name label : picture of the Mac screen with a red label strip
S() { sleep ${3:-0.6}; import -window root -crop 640x480+191+133 +repage /tmp/r386.png; convert /tmp/r386.png -gravity north -background '#c00000' -splice 0x20 -fill white -pointsize 16 -annotate +0+1 "$2" $SH/$1.png; }
sheet() { local out=$1; shift; local a=(); for s in "$@"; do a+=($SH/$s.png); done; montage -tile 2x -geometry +3+3 -background '#404040' "${a[@]}" $SH/$out.png; }
menu() { hold $1 143; rel $2 $3; }   # title x, item x, item y
Ablage=258; Bearb=330; Gruppe=402; Pal=466; Einst=550
tool() { case $1 in arrow) c 209 176;; group) c 233 176;; line) c 209 200;; double) c 233 200;; rect) c 209 224;; polygon) c 233 224;; circle) c 209 248;; ellipse) c 233 248;; arc) c 209 272;; curve) c 233 272;; point) c 209 296;; text) c 233 296;; move) c 209 320;; copy) c 233 320;; rotate) c 209 344;; scale) c 233 344;; mirror) c 209 368;; explode) c 233 368;; esac; }
new() { cmd n; sleep 3; }
save() { cmd s; sleep 2; t "$1"; k Return; sleep 4; }
close() { cmd w; sleep 2; }
view() { xdotool keydown Super_L; k shift+1; xdotool keyup Super_L; sleep 1.5; dc 450 252; cmd a; t ${1:-300}; k Return; sleep 3; }
opt() { xdotool keydown Super_L; k "$1"; xdotool keyup Super_L; sleep 1; }
new() { cmd n; sleep 3; view; }
textsize() { dc 233 296; t $1; k Tab; t $1; k Return; sleep 1.5; }
put() { t "$1"; k Return; sleep 1; c $2 $3; sleep 1; c 463 279; sleep 1; }   # text, click place, Abbruch the next Text: dialog
boot() { WORKSHOP=${WORKSHOP:?set WORKSHOP} bash $J/scripts/start.sh 386; sleep 45; resume; k Return; sleep 3; }
prog() { sleep 0.5; t "Versacad"; sleep 0.5; t ""; }
open_() { cmd o; sleep 2; t "$1"; sleep 0.5; k Return; sleep ${2:-5}; }
dlg() { menu $1 $2 $3; sleep 2; S $4 "$5" 1; k Return; sleep 2; }                 # title x, item x y, shot, label
sub() { hold $1 143; mv_ $2 $3; sleep 0.8; mv_ $4 $3; rel $4 $5; sleep 2; S $6 "$7" 1; k Return; sleep 2; }
# attr X Y VALUE : set one field of the Attribute palette and make it the default
attr() { cmd p; sleep 1.5; dc $1 $2; cmd a; t $3; c 396 244; S ${4:-atmp} "Attribute: $5, then Default" 1; c 300 166; sleep 1; }
aline() { tool arrow; new; attr $2 $3 $4 at_$1 "$5"; tool line; c 350 300; c 600 300; S ln_$1 "line with $5" 1.5; save k_line_$1; close; }
# pair NAME TABS VALUE LABEL : new drawing, set one attribute (Tab order Ebene Stift Farbe Dichte Weite Typ), draw the k_line line
pair() { tool arrow; new; cmd p; sleep 1.5; local i; for ((i=0;i<$2;i++)); do k Tab; done; t $3; k Tab; S at_$1 "Attribute $4" 1; c 300 166; sleep 1; tool line; c 350 300; c 600 300; S ln_$1 "line, $4" 1.5; save k_$1; close; }
pair() { tool arrow; new; cmd p; sleep 1.5; c 396 244; c 300 166; sleep 1; cmd p; sleep 1.5; local i; for ((i=0;i<$2;i++)); do k Tab; done; t $3; k Tab; S at_$1 "Attribute $4 (after Default)" 1; c 300 166; sleep 1; tool line; c 350 300; c 600 300; S ln_$1 "line, $4" 1.5; save k_$1; close; }
reset_attr() { cmd p; sleep 1.5; c 396 244; c 300 166; sleep 1; }
view0() { opt shift+1; dc 450 220; cmd a; t 0; dc 625 220; cmd a; t 0; dc 450 252; cmd a; t 300; k Return; sleep 3; }
new() { cmd n; sleep 4; view0; }
pt() { t $1; k Tab; t $2; k Return; sleep 1.5; }    # typed point (Eingabe palette in front)
xx() { c 389 167; }                                 # close Eingabe
rect40() { k b; cmd i; sleep 2; pt 40 100; pt 140 160; xx; tool arrow; }
