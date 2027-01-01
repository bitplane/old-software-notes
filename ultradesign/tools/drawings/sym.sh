# sym.sh NAME "setup steps" pt [pt...] : fresh drawing, set up insertion, place the selected assembly at each point, save
J=~/work/ultradesign; export DISPLAY=:479
d() { python3 -B -I $J/amiga/drive.py 479 "$@"; }
am() { bash $J/scripts/am.sh $1; }
lm() { xdotool keydown Super_L; sleep .3; xdotool keydown m; sleep .15; xdotool keyup m; sleep .2; xdotool keyup Super_L; sleep 1.5; }
name=$1; setup=$2; shift 2
sleep 1
lm; d 300,300,1 "@load blank.uvw/view" Return sleep:2; lm
d 500,380,1 sleep:.6 500,380,3 sleep:.8
bash $J/scripts/menu.sh ul-$name 703 49 720 62; d sleep:2 298,325,1 sleep:.8 358,502,1 sleep:2.5; am i; d sleep:2 shot:req-$name 420,482,1 sleep:.5 "@${SYM:-Tri}" Return sleep:.8 370,502,1 sleep:1.5
d 500,380,1 sleep:.6 500,380,3 sleep:.8
if [ -n "$setup" ]; then am s; d $setup shot:set-$name 430,430,1 sleep:1.5; fi
for p in "$@"; do am p; d $p,1 sleep:2.5; done
lm; d 300,300,1 "@save $name.uvw/view" Return sleep:2.5; lm
d 500,380,1 sleep:.6 500,380,3 sleep:.8 shot:v-$name
