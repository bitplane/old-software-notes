# arrow.sh NAME toggle-steps : line (20,30)-(120,30) drawn by mouse with arrowhead buttons set, then saved
J=~/work/ultradesign; export DISPLAY=:479
d() { python3 -B -I $J/amiga/drive.py 479 "$@"; }
lm() { xdotool keydown Super_L; sleep .3; xdotool keydown m; sleep .15; xdotool keyup m; sleep .2; xdotool keyup Super_L; sleep 1.5; }
name=$1; shift
lm; d 300,300,1 "@load blank.uvw/view" Return sleep:1.5; lm
d 500,300,3 sleep:.8 $* sleep:.8 227,489,1 sleep:1 609,489,1 sleep:1 500,300,3 sleep:1.5 shot:ar-$name
lm; d 300,300,1 "@save $name.uvw/view" Return sleep:2.5; lm
