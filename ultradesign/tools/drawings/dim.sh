# dim.sh NAME MODE_Y : dimension the slanted line (40,40)-(120,80) with the toolbar mode at height MODE_Y, render, save
J=~/work/ultradesign; export DISPLAY=:479
d() { python3 -B -I $J/amiga/drive.py 479 "$@"; }
lm() { xdotool keydown Super_L; sleep .3; xdotool keydown m; sleep .15; xdotool keyup m; sleep .2; xdotool keyup Super_L; sleep 1.5; }
d 930,51,1 sleep:1.5 300,300,1 "@load blank.uvw/view" Return sleep:1.5 "@line 40,40 120,80" Return sleep:1; lm
d 500,300,1 sleep:.6 500,300,3 sleep:.8
xdotool keydown 70; sleep .15; xdotool keyup 70; sleep 2
d 120,$2,1 sleep:1 304,462,1 sleep:1.5 610,358,1 sleep:1.5 380,280,1 sleep:2 shot:$1-p 121,510,1 sleep:2 500,300,3 sleep:1
d 930,51,1 sleep:1.5 300,300,1 "@save $1.uvw/view" Return sleep:2.5; lm
d shot:$1
