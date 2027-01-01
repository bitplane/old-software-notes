#!/bin/bash
# draw.sh NAME... - for each name: restart the program, type the steps of that drawing, save as NAME.ids, picture d-NAME
. ~/work/minos/my/fine-lib.sh
reg() { sed -E "s/^\"$1\"=.*/\"$1\"=\"$2\"/" $W/box/pfx/user.reg > $W/my/user.reg.new && cat $W/my/user.reg.new > $W/box/pfx/user.reg; }
A=(f:POLY "P3:-20,-30,0 10,30,0" z); B=(f:POLY "P3:10,-30,0 -20,30,0" z)
RED="466,838 T:-5,0 k:Escape"; BLK="483,838 T:-5,0 k:Escape"; DASH="476,825 w:.3"; THICK="443,825 w:.25"
spec() { case $1 in
 line-base) K=("${A[@]}");;
 line-black) K=("${A[@]}" $BLK);;
 line-red) K=("${A[@]}" $RED);;
 line-black-dashed) K=("${A[@]}" $DASH $BLK);;
 line-black-dashdot) K=("${A[@]}" $DASH $DASH $BLK);;
 line-black-width-02) K=("${A[@]}" $THICK $BLK);;
 line-black-width-08) K=("${A[@]}" $THICK $THICK $THICK $THICK $THICK $THICK $THICK $BLK);;
 line-named) K=("${A[@]}" f:NAME T:-5,0 V:WALL_A z);;
 line-moved) K=("${A[@]}" f:MOVE T:-5,0 "L:0,0,0 0,-20,0" k:Return z);;
 line-two) K=("${A[@]}" "${B[@]}");;
 line-two-reversed) K=("${B[@]}" "${A[@]}");;
 line-two-deleted) K=("${A[@]}" "${B[@]}" f:DEST w:.8 'V:$PLYN_2' k:Return z);;
 point-one) K=(f:POLY "P3:-5,0,0" z);;
 rect-command) K=(f:RECT "L:-20,-30,0 10,30,0" z);;
 polyline-63) K=(POLY63);;
 circle-one) K=(f:CTR V:15 "L:0,0,0" k:Return z);;
 arc-ccw) K=(f:ARC3 "L:0,20,0 -20,0,0 0,-20,0" z);;
 arc-cw) K=(f:ARC3 "L:0,-20,0 -20,0,0 0,20,0" z);;
 arc-across-zero) K=(f:ARC3 "L:-14,14,0 0,19.79899,0 14,14,0" z);;
 arc-over-half) K=(f:ARC3 "L:20,0,0 -20,0,0 0,-20,0" z);;
 curve-12-points) K=(f:CDES "P3:-20,-40,0 0,-35,0 -20,-28,0 10,-20,0 -30,-12,0 0,-5,0 -10,5,0 20,10,0 -30,18,0 0,25,0 -20,32,0 10,40,0" z);;
 curve-through-10) K=(f:CPAS "P3:-20,-40,0 0,-31,0 -20,-22,0 10,-13,0 -30,-4,0 0,5,0 -10,14,0 20,23,0 -30,32,0 0,40,0" z);;
 coords-huge) K=(f:POLY "P3:-1000000.5,-2000000.25,0 1000000.5,2000000.25,0" z);;
 coords-fine) K=(f:POLY "P3:-12.345678,-23.456789,0.000012 0.000034,0,-0.001 12.345678,23.456789,99999.5" z);;
 units-inch|units-metre) K=("${A[@]}");;
 text-plate) K=(f:TEXT V:PLATE P:0,0,0 k:Return z);;
 text-height-20) K=(f:TEXT V:PLATE row:5 w:.3 V:20 row:9 P:0,0,0 k:Return z);;
 text-spacing-6) K=(f:TEXT V:PLATE row:4 w:.3 V:6 row:9 P:0,0,0 k:Return z);;
 text-top) K=(f:TEXT V:PLATE row:6 row:9 P:0,0,0 k:Return z);;
 text-bottom) K=(f:TEXT V:PLATE row:6 row:6 row:9 P:0,0,0 k:Return z);;
 text-right) K=(f:TEXT V:PLATE row:7 row:9 P:0,0,0 k:Return z);;
 text-left) K=(f:TEXT V:PLATE row:7 row:7 row:9 P:0,0,0 k:Return z);;
 text-2d-element) K=(f:TEXT V:PLATE row:3 row:9 P:0,0,0 k:Return z);;
 text-symbols) K=(f:TEXT row:4 V:4 row:1 "V:AB 12 é-à-ç !?&()+%" row:9 P:0,0,0 k:Return z);;
  text-long) K=(f:TEXT row:4 V:1 row:5 w:.3 V:4 row:1 "V:$(for i in $(seq 1 30); do printf 'N%02d456789.' $i; done)" row:9 P:0,0,0 k:Return z);;
 hatch-square) K=(f:SHAP "P3:-20,-20,0 10,-20,0 10,20,0 -20,20,0" z f:HTCH V:2 T:10,0 w:.8 k:Return w:1 k:Return w:1 z);;
 hatch-angle-75) K=(f:SHAP "P3:-20,-20,0 10,-20,0 10,20,0 -20,20,0" z f:HTCH V:2 row:1 V:75 row:4 T:10,0 w:.8 k:Return w:1 k:Return w:1 z);;
 hatch-step-5) K=(f:SHAP "P3:-20,-20,0 10,-20,0 10,20,0 -20,20,0" z f:HTCH V:5 T:10,0 w:.8 k:Return w:1 k:Return w:1 z);;
 hatch-hole) K=(f:SHAP "P3:-20,-20,0 10,-20,0 10,20,0 -20,20,0" z f:SHAP "P3:-12,-8,0 2,-8,0 2,8,0 -12,8,0" z f:HOLE T:10,0 T:2,0 ok z f:HTCH V:2 T:10,15 w:.8 k:Return w:1 k:Return w:1 z);;
 plane-level) K=(f:PL3P "L:0,0,7 30,0,7 0,20,7" k:Return z);;
 plane-sloped) K=(f:PL3P "L:10,0,0 0,20,0 0,0,30" k:Return z);;
 solid-sphere) K=(w:.5 f:ARC3 "L:0,0,-15 15,0,0 0,0,15" z f:REVO B:15,0 w:.5 ok w:1 z);;
 solid-torus) K=(w:.5 f:CIR3 "L:25,0,0 20,0,5 15,0,0" z f:REVO B:25,0 w:.5 "L:0,0,0 0,0,1" k:Return w:1 z);;
 solid-extrude-circle) K=(f:CTR V:10 "L:0,0,0" k:Return z f:CYL T:10,0 w:.5 "L:0,0,0 0,0,20" ok w:1 z);;
 solid-extrude-string) K=(f:POLY "P3:-10,20,0 -10,0,0 10,0,0 10,20,0" f:ARC3 "L:10,20,0 0,30,0 -10,20,0" k:Return f:STR T:10,10 T:0,30 ok z f:CYL T:10,10 "L:0,0,0 0,0,12" ok z);;
 surface-extrude-curve) K=(f:CDES "P3:-20,-30,0 0,-10,0 -20,10,0 0,30,0" z f:CYL row:2 row:1 T:-10,0 "L:0,0,0 0,0,15" ok z);;
 solid-bar-32|solid-bar-8) K=($([ $1 = solid-bar-8 ] && echo "f:DSPM row:2 V:8 k:Return z") f:CCYL "L:0,-20,0 0,20,0" V:8 k:Return w:1 z); true;;
 solid-pipe-round) K=(w:.5 f:CIR3 "L:0,3,0 0,0,3 0,-3,0" z f:POLY "P3:0,0,0 20,0,0 20,30,0" z f:PIPE A:0,3 w:.5 C:10,0 w:.5 ok w:1 z);;
 lines-300-drawn) K=(f:POLY "P3:-40,-40,0 -30,-40,0" z f:MOVE T:-35,-40 row:2 w:.4 V:299 w:.4 "L:0,0,0 0,0.25,0" w:3 z);;
 lines-in-sets) K=(f:POLY "P3:-40,-40,0 -35,-40,0" z f:MOVE T:-37,-40 row:2 w:.4 V:99 row:4 w:.4 "L:0,0,0 0,0.75,0" w:2 z f:MOVE T:-37,-39.25 row:2 w:.4 V:5 w:.4 "L:0,0,0 8,0,0" w:2 z);;
 everything) K=(f:POLY "P3:-40,-40,0 -40,40,0 30,40,0" z 466,838 w:.5 T:-5,40 w:.5 k:Escape z f:SHAP "P3:-30,-30,0 -10,-30,0 -10,-10,0 -30,-10,0" z f:HTCH V:2 T:-20,-10 k:Return z f:CTR V:8 "L:-20,10,0" k:Return z f:ARC3 "L:-30,25,0 -20,35,0 -10,25,0" z f:CDES "P3:0,-40,0 10,-30,0 -5,-20,0 5,-10,0" z f:BOX "L:0,0,0 20,15,10" z f:CCYL "L:10,25,0 10,25,20" V:6 k:Return z f:TEXT V:ALL row:9 P:25,0,0 k:Return z);;
 solid-extrude-circle-8) K=(f:DSPM row:2 V:8 k:Return z f:CTR V:10 "L:0,0,0" k:Return z f:CYL T:10,0 w:.5 "L:0,0,0 0,0,20" ok w:1 z);;
 *) echo "no spec $1"; return 1;; esac; }
up
for n in "$@"; do
  spec $n || continue
  case $n in units-inch) reg Unit 25.400000;; units-metre) reg Unit 1000.000000;; esac
  stop; start || { echo "FAIL start $n"; continue; }
  case $n in solid-sphere|solid-torus|solid-pipe-round) ;; *) m f:TOP w:.5;; esac
  if [ "${K[0]}" = POLY63 ]; then P=(); for i in $(seq 0 62); do P+=("$((-31+i)),$((-8+i%2*16)),0"); done; m f:POLY; pts "${P[@]}"; m k:Return k:Return w:.5 z; else m "${K[@]}"; fi
  f=$W/box/pfx/drive_c/work/$n.ids; [ -e $f ] && mv $f $W/my/old/$n.ids.$(date +%s)
  shot d-$n; m saveall:$n; [ -e $f ] && echo "saved $n $(stat -c %s $f)" || echo "NOSAVE $n"
  stop; reg Unit 1.000000; reg Circle 32
done
down
