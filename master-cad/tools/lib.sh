# source inside the box: d move X Y | d click X Y | d button N | s NAME
cd ~/work/master-cad
d(){ python3 scripts/drive.py --desktop $PWD :124 "$@"; }
s(){ import -display :124 -window root shots/$1.png; }
c(){ d move $1 $2; sleep 0.6; d button 1; sleep 1; }
menu(){ d move 630 0; sleep 1.5; d move $1 9; sleep 1.5; d move $2 $3; sleep 1; d button 1; sleep 2; }
k(){ DISPLAY=:124 xdotool key --delay 120 "$@"; sleep 0.8; }          # k Return ; k BackSpace BackSpace
t(){ DISPLAY=:124 xdotool type --delay 120 -- "$1"; sleep 0.8; }
r(){ d button 3; sleep 1.5; }                                       # right click: end / cancel
p(){ c "$1" "$2"; }                                                  # a point on the drawing
cc(){ d move $1 $2; sleep 0.5; DISPLAY=:124 xdotool keydown Control_L; sleep 0.4; d button 1; sleep 0.4; DISPLAY=:124 xdotool keyup Control_L; sleep 1.5; }  # Ctrl-click = typed coordinates
sheet(){ n=$1; shift; (cd shots; montage -label %t "$@" -tile 2x -geometry 640x400+3+3 -pointsize 14 $n.png); }   # sheet out a b c
bs(){ for i in $(seq $1); do DISPLAY=:124 xdotool key BackSpace; sleep 0.15; done; }
saveas(){ menu 87 87 111; sleep 3; k Escape; t "C:\\$1.OBJ"; s name_$1; k Return; sleep 5; }   # File > Save as; Esc empties the box (it keeps the last name)
new(){ menu 87 87 31; sleep 2; c 272 257; sleep 2; }                  # File > New, CONTINUE
openf(){ menu 87 87 47; sleep 3; t "$1.OBJ"; k Return; sleep 9; s o_$1; }   # File > Open; typed into the item selector's Selection line
