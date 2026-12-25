#!/bin/bash
# fl.sh - the faucet film: every step by mouse at the speed of a hand. Runs on EMU_HOST in the work folder. Positions are the faucet's own millimetres.
. $HOME/tmp/cad-draw-learn/tools/lib.sh; . tools/hand.sh; . tools/plans.sh
OX=${OX:-550.7}; OY=${OY:-607.1}; PX=${PX:-5.467}
mm() { python3 -c "print('%d %d'%(round($OX+$PX*($1)),round($OY-$PX*($2))))"; }
WD=${WDIR:-wf}; mark() { echo "$(date +%s.%N) $*" >> ${MARKS:-marks.txt}; }
hc() { local q; for q in "$@"; do glide $(mm ${q%,*} ${q#*,}); mark "c:$q"; xdotool click 1; sleep .3; done; }
hs() { local q; for q in "$@"; do glide ${q%,*} ${q#*,}; mark "s:$q"; xdotool click 1; sleep .3; done; }
[ "$FAST" ] && glide() { xdotool mousemove $(( $1-3 )) $(( $2-2 )); sleep .05; xdotool mousemove $1 $2; HX=$1; HY=$2; sleep .12; }
see() { import -window root PNG8:shots/$1.png; }
hb() { local s=$1; shift; want $s; sleep .25; hs "$@"; }                     # click in a box of that size
hmenu() { local x k; read -r x k < <(python3 tools/menukeys.py $1); mark "m:$1"; glide $x 37; xdotool click 1; sleep .3; xdotool key --delay 85 $k; sleep .55; xdotool key Return; mark "M:$1"; sleep .5; }
key() { M m:1200,900 k:$1; }
colour() { hs 410,73; want 430x350; [ "$2" ] && hs $2; hs 635,618; want 400x420; IFS=, read -r r g b <<<"$1"; hs 602,391; xdotool key Home shift+End; ht $r; xdotool key Tab; ht $g; xdotool key Tab; ht $b; hs 780,545; want 430x350; hs 794,590; gone; clock "colour $1"; }
MODE_FRAME=631,375; MODE_FILL=631,395; MODE_BOTH=631,415
# hol "START" p "x,y ..." b "c1 c2 end" ... n "START" p ... : an outline by hand
hol() { hc $1; shift; local first=1 k w q; while [ $# -gt 0 ]; do k=$1; shift
  if [ $first ]; then want 360x190; sleep .2; case $k in p) hs 592,472;; b) hs 592,522;; esac; first=; else hr; want 370x250; sleep .15; case $k in p) hs 577,501;; b) hs 577,551;; n) hs 577,451; gone; sleep .2; hc $1; shift; first=1; continue;; esac; fi
  gone; sleep .15; for q in $1; do hc $q; done; shift; done; hr; want 370x250; sleep .15; hs 757,502; gone; sleep .3; }
width() { hs 205,73; want 380x320; xdotool key Home shift+End; ht $1; xdotool key Return; gone; clock "width $1"; }
selh() { hmenu Selection.Select; hc "$@"; }
nosel() { mn Selection.AreaDeselect.All; sleep .3; key space; sleep .5; }
undo() { local i; for i in $(seq $1); do M m:1200,900 k:alt+BackSpace w:.4; done; }
f7() { M m:1200,900 k:F7 w:.3; }
dimh() { if [ "$DIM1" ]; then mn Special.Dimension.Distance; else hmenu Special.Dimension.Distance; DIM1=1; fi; hc "$@"; }          # two points, place of the line, place of the number
lab() { mn Design.LineEditor; want 460x250; hs 669,433; xdotool key Home shift+End; ht "$1"; hs 599,473; xdotool key Home shift+End; ht $3; hs 709,580; gone; hc $2; }
cdw() { [ -f fl.cdw ] || { M 620,496 w:.6; touch fl.cdw; }; }     # into our own folder, once after each start
ticked() { import -window root -crop 9x9+455+625 +repage gray:- | od -An -tu1 | tr -s " " "\n" | awk "\$1!=\"\" && \$1<100{n++} END{exit !(n>4)}"; }
tick() { if [ "$1" ]; then ticked || hs 457,629; else ticked && hs 457,629; fi; sleep .2; true; }      # the MPI box keeps its state, so look first
sv() { C File.SaveAs; want 420x340; cdw; tick $2; hs 519,388; xdotool key Home shift+End; ht $1; [ "$2" ] && see mpi-$1; hs 805,585; sleep 1; [ "$(box)" ] && { see save-$1; echo "save box $(box)"; M k:Return w:.5; }; ls -la $WD | grep -i "$1"; }
a() { clock "== $1"; sleep .25; mark "$1"; see "$1"; sleep .25; }      # a finished stage: the picture stands still here
out() { glide 1262 40; }
s_start() { [ -f fl.cdw ] && rm fl.cdw; fresh; T0=$(date +%s.%N); }
s_setup() { out; sleep 1; a empty; hmenu View.DisplayModes; hb 500x280 555,422 828,553; gone; clock widths
 hmenu View.SheetFormat; hb 510x330 496,435 781,425 834,580; gone; clock sheet
 hmenu View.Scale; want 350x270; hs 716,428 754,550; want 380x120; see warn; hs 540,516; hb 440x370 807,377 807,477 699,640; gone; hmenu View.Page; clock "scale and grid"
 hmenu View.SetOrigin; hc 0,0; key space; a f-setup; }
s_washer() { width 0.7; colour 20,20,20 $MODE_BOTH; hmenu Design.Outline; hol -7.5,0 p "-7.5,4 7.5,4 7.5,0" n -2,0 p "-2,4 2,4 2,0"; selh 7.5,2; hmenu Shape.Copy; hc 0,0 80,14; nosel; a f-washer; }
s_cup() { colour 90,75,30; hmenu Design.Outline; hol -10,1 p "-10,7 10,7 10,1 8,1 8,4 -8,4 -8,1" n -2,4 p "-2,7 2,7 2,4"; selh 10,4; hmenu Shape.Copy; hc 0,0 80,33; nosel; selh 10,4; hmenu Special.Hatch.Union; nosel; selh 90,37; hmenu Special.Hatch.Union; nosel; a f-cup; }
s_spin() { hmenu Design.Outline; hol -6,7 p "6,7 6,24 4,25 4,56 -4,56 -4,25 -6,24"; width 0.25; hmenu Draw.Line; hc -6,8.5 6,9.5; selh 6,9.5; hmenu Construction.MultipleCopy.Distance; hc 0,11 0,23 0,9; want 560x424; see mult; hs 560,338; xdotool key Home shift+End; ht 6; hs 759,663; gone; nosel; width 0.7; a f-spin
 hmenu Design.Outline; hol -3.5,-2.5 p "3.5,-2.5 3.5,0 2,0 2,7 -2,7 -2,0 -3.5,0"; a f-screw; }
s_handle() { hmenu Design.Outline; hol -7,53 p "7,53" b "9,58 20,57 27,56 33,55 33,66 27,65 18,64 10,64 6,68 3,71 -3,71 -6,68 -10,64 -18,64 -27,65 -33,66 -33,55 -27,56 -20,57 -9,58 -7,53"; a f-handle
 hmenu Selection.Area.Interior; hc -36,-5 36,74; hmenu Selection.BuildGroup; see f-grouped; nosel; a f-group; }
s_body() { hmenu Design.Outline; hol -10,-44 p "10,-44 10,-22 22,-22 22,-19" b "17,-17 17,-12 17,-6" p "17,23 -17,23 -17,15" b "-42,19 -70,20 -70,-12" p "-54,-12" b "-54,2 -38,-1 -17,-5" p "-17,-6" b "-17,-12 -17,-17 -22,-19" p "-22,-22 -10,-22" n -5,-44 p "5,-44 5,0 6.5,0 6.5,-3 12,-3 12,23 -12,23 -12,11" b "-40,15.5 -67,17 -67,-12" p "-57,-12" b "-57,5.5 -40,3 -12,-1.5" p "-12,-3 -6.5,-3 -6.5,0 -5,0"; a f-body; }
s_front() { selh 22,-20.5; hmenu Special.Hatch.Union; nosel; a f-bodyhatch; selh 33,60; hmenu Shape.Foreground; nosel; out; a f-front; }
s_bonnet() { hmenu Design.Outline; hol 6,16 p "12,16 12,23 17,23 17,32 10.5,32 10.5,42 7.5,42 7.5,34 4,34 4,32 6,32"; hmenu Design.Outline; hol 4,49 p "12,49 14,47 14,36 10.5,36 10.5,45 7.5,45 7.5,40 4,40"; a f-half
 selh 16,32 14,46; f7; hmenu Shape.Reflect.Line; hc 0,-50 0,74; f7; nosel; a f-mirror
 selh 12,47 -12,47; hmenu Special.Hatch.Union; nosel; hmenu Special.HatchParameters; want 560x420; see hpar; hs 514,598; xdotool key Home shift+End; ht 135; hs 759,665; gone; selh 16,32 -16,32; hmenu Special.Hatch.Union; nosel; a f-hatched; }
s_pack() { colour 85,25,15; hmenu Draw.Rectangle; hc 4,34 7.5,40 -4,34 -7.5,40; a f-pack; }
s_water() { colour 60,80,100 $MODE_FILL; hmenu Draw.Rectangle; hc -6,-44 6,0; a f-water1; selh 0,-30; hmenu Shape.Background; nosel; a f-water; }
angle() { hmenu Special.HatchParameters; want 560x420; hs 514,598; xdotool key Home shift+End; ht $1; hs 759,665; gone; }
s_seat() { angle 45; colour 90,75,30 $MODE_BOTH; hmenu Design.Outline; hol 85,-12 p "94,-12 94,-7 86.5,-7 86.5,-4 85,-4"; selh 94,-10; f7; hmenu Shape.Reflect.Line; hc 80,-40 80,60; f7; selh 94,-10; hmenu Special.Hatch.Union; nosel; a f-seat; }
s_dims() { hmenu Special.DimParameters; want 540x440; hs 698,583; xdotool key Home shift+End; ht 5; see dp; hs 848,637; gone; dimh 75,-12 85,-12 80,-18 80,-17.5; dimh 73.5,-4 86.5,-4 80,2 80,2.5; dimh 72,34 88,34 80,28 80,28.5; dimh 72.5,14 87.5,14 80,8 80,8.5; dimh 72.5,14 72.5,18 66,16 65,16; dimh 78,18 82,18 80,21 80,21.5; a f-dims; }
s_label() { lab Cup 100,36 5; lab Washer 100,15 5; lab Seat 100,-10 5; a f-label; }
s_open() { selh 33,60; hmenu Shape.Move; hc 0,0 0,6; nosel; a f-up; colour 60,80,100 $MODE_FILL; hmenu Design.Outline; hol 6,-4.5 p "14,-4.5 14,17 -14,17 -14,13" b "-41,17 -68.5,18.5 -68.5,-12" p "-66,-12 -66,-40 -58,-40 -58,-12 -55.5,-12" b "-55.5,4 -39,1 -14,-3.5" p "-14,-4.5 -6,-4.5 -6,0 6,0"; a f-wopen; selh -62,-30; hmenu Shape.Background; nosel; a f-open; }
zoom() { hmenu View.ZoomArea; hc $2 $3; key space; out; sleep .8; a $1; hmenu View.Page; sleep .5; key space; out; sleep .5; }
s_zoom() { out; key space; a f-done; zoom z-rim -24,-14 24,20; zoom z-sizes 60,-24 122,45; }
s_plain() { sv faucet mpi; mkdir -p keep; mv $WD/faucet.MPG $WD/faucet.MPI keep/; ls keep; }
s_named() { mark i1; sv faucet mpi; out; a f-saved; }
load() { C File.Load; sleep .6; [ "$(box)" = 380x150 ] && M k:n w:.4; want 420x340; cdw; tick $2; hs 519,388; xdotool key Home shift+End; ht $1.mpg; see load-$1$2; hs 805,585; sleep 1.5; echo "after load: $(box)"; key space; sleep .6; }
s_trap() { rm fl.cdw; T1=$T0; fresh; T0=$T1; load faucet; out; a f-trap; zoom z-thirty 60,-24 122,45; load faucet mpi; hmenu View.Page; sleep .5; out; a f-back; zoom z-fifteen 60,-24 122,45; }
s_last() { xdotool mousemove 1100 800; key2 space; sleep .6; out; sleep .8; a f-last; zoom z-open -24,-8 24,26; }
key2() { xdotool key $1; }
s_relabel() { [ -f fl.cdw ] && rm fl.cdw; fresh; T0=$(date +%s.%N); load plain mpi; hmenu View.Page; sleep .5; s_label; sv faucet mpi; }      # the lettered drawing again from the unlettered one, off the film
TAKE=${TAKE:-a}
s_rec() { mkdir -p rec; out; ffmpeg -y -loglevel info -thread_queue_size 512 -f x11grab -framerate 30 -video_size 1280x960 -draw_mouse 1 -i :491 -t 1500 -c:v libx264rgb -preset ultrafast -threads 4 -qp 0 rec/$TAKE.mkv </dev/null >rec/$TAKE.log 2>&1 & echo $! > rec/pid; for i in $(seq 200); do grep -q "Output #0" rec/$TAKE.log && break; sleep .05; done; date +%s.%N > rec/$TAKE.t0; sleep 1; }
s_stoprec() { sleep 1; kill -INT $(cat rec/pid); for i in $(seq 100); do kill -0 $(cat rec/pid) 2>/dev/null || break; sleep .1; done; ls -la rec; }
again() { [ -f fl.cdw ] && rm fl.cdw; fresh; load $1 mpi; hmenu View.Page; sleep .5; key space; out; sleep .6; a $2; }
s_tdata() { T0=$(date +%s.%N); again faucet t-shut; s_open; sv open mpi; again open t-open; s_last; }
