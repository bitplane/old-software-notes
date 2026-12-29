export D=${D:-2734}
T=$(dirname "$(readlink -f "${BASH_SOURCE[0]}")")
export W=${W:-$HOME/tmp/oc-try-technobox-cad4-win}
d(){ $T/d.sh "$@"; }
pt(){ d t 0 w 1 k BackSpace k BackSpace t "$1" k Tab t "$2" k Return w 1; }
new(){ d w 2 c 43 27 w 1 c 80 50 w 3 k Return w 6; }   # Neu dialog opens as A4 landscape, Return = OK
tool(){ d c $1 $2 w 1 k alt+a w 1; }
# click a point given in sheet mm (view as after Datei > Neu, A4 landscape)
sx(){ awk "BEGIN{printf \"%d\", 73+2.305*$1}"; }; sy(){ awk "BEGIN{printf \"%d\", 566-2.305*$1}"; }
mm(){ d c $(sx $1) $(sy $2) w 1; }
# edit toolbox: 0 Kopiere 1 Bewege 2 Drehe 3 Vergroessere 4 Spiegle 5 Rotiere 6 Gruppe 7 Symbol 8 Schraffur
edit(){ tool 18 $((343+23*$1)); }
arrow(){ d c 14 51 w 1; }
savetcd(){ d c 43 27 w 1 c 80 121 w 2 dd 150 110 t "$1.tcd" k Return w 4; }
esc(){ d r 600 200 w 1; }
# draw and mark: circle centre x y radius r
circ(){ tool 15 128; pt $1 $2; pt $(($1+$3)) $2; esc; }
line(){ tool 15 82; pt $1 $2; pt $3 $4; esc; }
mark(){ arrow; mm $1 $2; }
# command first: press edit button N, dismiss "nothing marked", click the element at sheet mm X Y
on(){ d c 18 $((343+23*$1)) w 2 k Return w 1; mm $2 $3; d k alt+a w 1; }
# Shift+right click = "Break" (CAD4BHV.INI [Mouse]): leave the running command
brk(){ DISPLAY=:$D xdotool keydown Shift_L; d r 600 200; DISPLAY=:$D xdotool keyup Shift_L; sleep .5; }
clear_(){ brk; d k ctrl+Home w 1 k Delete w 2; }
esc(){ d r 600 200 w 1; }
dim(){ d c $1 $2 w 1 k alt+a w 1; }
saveas(){ d c 43 27 w 1 c 80 121 w 2 c 390 325 c 172 369 w 1 dd 150 110 t "$1.dxf" s $1_dlg k Return w 4; }
