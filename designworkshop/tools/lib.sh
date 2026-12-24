# lib.sh - source this. Words for m: BL x,y,z e,s,v = block tool with numbers (P = where the pointer presses)
cd $HOME/tmp/designworkshop-learn
P=${P:-400,450}; Q=${Q:-425,458}
A="22,108 w:.3"                       # arrow tool
at(){ IFS=, read a b c <<<"$1"; echo "m:$P w:.3 k:x w:.15 t:$a k:Tab t:$b k:Tab t:$c k:Return w:.3"; }   # crosshair to x,y,z
by(){ IFS=, read a b c <<<"$1"; echo "k:e w:.15 t:$a k:Tab t:$b k:Tab t:$c k:Return w:.3"; }              # crosshair by e,s,v
pull(){ echo "dn:$P w:.3 m:410,453 w:.15 m:$Q w:.3 $(by $1) up:$Q w:.4"; }                                  # press here, let go e,s,v further on
BL(){ echo "27,202 w:.3 $(at $1) $(pull $2)"; }
SV(){ echo "k:shift+ctrl+s w:1.2 k:Home k:shift+End t:c:\\work\\$1 k:Return w:2"; }
SV(){ echo "k:shift+ctrl+s w:1.2 k:Home k:shift+End t:c:\\work\\$1 k:Return w:3"; }
T(){ case $1 in arrow) c=22,108;; snap) c=49,108;; grid) c=22,127;; line) c=22,145;; rect) c=49,145;; arc) c=22,163;; circ) c=49,163;; pline) c=22,182;; text) c=49,182;; block) c=22,200;; wall) c=49,200;; pencil) c=22,218;; eraser) c=49,218;; open) c=22,237;; popen) c=49,237;; drop) c=22,255;; color) c=49,255;; rot) c=22,277;; plan) c=49,277;; trim) c=22,295;; south) c=49,295;; shape) c=22,313;; east) c=49,313;; faces) c=22,331;; arb) c=49,331;; eye) c=22,353;; look) c=49,353;; pct) c=36,371;; out) c=22,387;; in) c=49,387;; esac; echo "$c w:.35"; }
D2(){ echo "$(T $1) $(at $2) $(pull $3)"; }   # one drag of a drawing tool: line rect arc circ block
XY(){ IFS=, read a b c <<<"$1"; echo "k:x w:.15 t:$a k:Tab t:$b k:Tab t:$c k:Return w:.35"; }  # a typed point while something is being drawn
PL(){ local f=$1; shift; echo "$(T pline) $(at $f) $P w:.4"; for p in "$@"; do XY $p; done; }  # polyline with typed points; repeat the first to close it
pt(){ python3 -I $HOME/tmp/designworkshop-learn/tools/cam.py "$@"; }
add(){ IFS=, read a b c d e f <<<"$1,$2"; echo "$a $b $c $d $e $f" | awk '{printf "%g,%g,%g",$1+$4,$2+$5,$3+$6}'; }
GV(){ local p=$(pt $1); echo "m:$p w:.4 k:space w:.5 kd:alt w:.2 pr w:.3 m:$(pt $(add $1 0,0,$(awk "BEGIN{print $2/2}"))) w:.2 m:$(pt $(add $1 0,0,$2)) w:.4 rl w:.2 ku:alt w:.4"; }
GH(){ local p=$(pt $1); echo "m:$p w:.3 k:space w:.4 pr w:.3 m:$(pt $(add $1 $(awk -F, '{printf "%g,%g,0",$1/2,$2/2}' <<<"$2"))) w:.2 m:$(pt $(add $1 $2,0)) w:.4 rl w:.4"; }   # drag the handle at x,y,z sideways by e,s
C(){ echo "$(T arrow) $(pt $1) w:.4"; }   # click whatever is at x,y,z
VP="k:ctrl+j w:.9"; VS="201,41 w:.4 250,91 w:.5 410,111 w:.9"; VE="201,41 w:.4 250,91 w:.5 410,128 w:.9"; V3="k:ctrl+k w:.9"
_o(){ awk -F, -v A=$1 -v B=$2 -v C=$3 -v D=$4 '{printf "%d,%d",A+B*$1+.5,C+D*$2+.5}' <<<"$5"; }
pp(){ _o 504 6.68 394 6.68 $1; }   # x,y in the plan
ps(){ _o 504 6.68 561 -6.68 $1; }  # x,z in the south elevation
pe(){ _o 504 -6.68 561 -6.68 $1; } # y,z in the east elevation
dr(){ # dr FN from to: drag slowly between two points of view FN (pp ps pe), after a space jump
 local a=$($1 $2) b=$($1 $3); local m=$(awk -F'[, ]' '{printf "%d,%d",($1+$3)/2,($2+$4)/2}' <<<"$a $b"); echo "m:$a w:.3 k:space w:.3 pr w:.2 m:$m w:.2 m:$b w:.35 rl w:.4"; }
ck(){ echo "$($1 $2) w:.4"; }
NW="k:ctrl+w w:1.2 k:ctrl+n w:2.3 722,64 w:1.2"   # close (only after SV, so nothing is ever thrown away), new, maximise
B(){ echo "$(T block) $(at $1) $(pull $2) $(T block)"; }     # one block, then back to the arrow (a second click on a tool in use puts it away); it stays selected
MID(){ echo "$(at $1) pr w:.1 rl w:1.2"; }   # click at an exact x,y,z where the program waits for one
CC(){ echo "m:$(pt $1) w:.5 pr w:.1 rl w:1.2"; }   # click at x,y,z in the first perspective view (to the nearest half foot)
COL(){ IFS=, read a b c <<<"$1"; echo "d:49,255 w:1.5 d:431,241 w:.2 t:$a k:Tab w:.1 t:$b k:Tab w:.1 t:$c w:.3 k:Return w:.8"; }  # colour of what is selected, and of the next objects, 0 to 255
MAT(){ echo "880,271 w:.6 k:Home $(for i in $(seq $1); do printf 'k:Down '; done) k:Return w:.6"; }  # material by its place in the list
PHA(){ echo "880,249 w:.6 k:Home $(for i in $(seq $1); do printf 'k:Down '; done) k:Return w:.6"; }  # phase by its place in the list, counted from 0
GV(){ local p=$(pt $1); local h=$(awk "BEGIN{print $2-0.25}"); echo "m:$p w:.4 k:space w:.5 kd:alt w:.2 pr w:.3 m:$(pt $(add $1 0,0,$(awk "BEGIN{print $h/2}"))) w:.2 m:$(pt $(add $1 0,0,$h)) w:.4 rl w:.2 ku:alt w:.4"; }
GAB(){ echo "$VS $(dr ps $1 $3) $(dr ps $2 $3) $V3"; }  # after B: bring two top edges (x,z in the south elevation) together at a third point
OFF="$(T arrow) 640,690 w:.4"   # select nothing
pp(){ _o 503.5 8.74 394 8.74 $1; }    # fresh model, maximised (measured with rs/gridpos.py)
ps(){ _o 503.5 8.74 613 -8.74 $1; }
pe(){ _o 503.5 -8.74 613 -8.74 $1; }
NM(){ echo "d:890,227 w:.3 t:$1 k:Return w:.6 $(T arrow) w:.2"; }        # name of what is selected
ANG(){ echo "d:890,147 w:.3 t:$1 k:Return w:.8 $(T arrow) w:.2"; }       # its angle
FN(){ echo "k:Home k:shift+End t:c:\\work\\$1 k:Return w:2.5"; }
X3(){ echo "33,41 w:.5 80,299 w:.5 300,299 w:1.5 $(FN $1)"; }             # Export 3D > DXF
XP(){ echo "33,41 w:.5 80,282 w:.5 300,299 w:1.5 $(FN $1)"; }             # Export 2D > PICT
X2(){ echo "33,41 w:.5 80,282 w:.5 300,333 w:1.5 $(FN $1)"; }             # Export 2D > DXF
XQ(){ echo "k:ctrl+equal w:5 k:shift+ctrl+s w:1.6 $(FN $1) w:1 k:ctrl+w w:2"; }  # Lights & Textures, save as 3DMF, close that window
ALL(){ echo "$OFF $(SV $1.dw) shot:$1 $(X3 $1-3d.dxf) $(X2 $1-2d.dxf) $(XP $1.pict) $(XQ $1.3dmf)"; }
