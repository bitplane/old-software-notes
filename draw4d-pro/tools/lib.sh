J=$HOME/work/draw4d-pro/amiga
d() { python3 $J/d2.py 161 "$@"; }
# New, default rectangle, fixed view 60/0/210
fresh() { d Escape sleep:2 n sleep:4 135,112,1 sleep:4 drag:3:225,48:260,97 sleep:5 550,397,1 sleep:5 drag:3:610,48:600,151 sleep:5 555,299,1 BackSpace Delete Delete Delete @60 Return 555,336,1 BackSpace BackSpace BackSpace Delete Delete Delete @210 Return sleep:2 565,361,1 sleep:5; }
selall() { d drag:3:225,48:260,108 sleep:4; }
BS="BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace Delete Delete Delete Delete Delete Delete Delete Delete Delete Delete Delete Delete"
REQ="mark:90,75,350,60"
BIG="mark:100,100,600,300"
saveas() { d stable $BIG drag:3:150,48:130,108 wait stable 160,120,1 stable 330,268,1 $BS "@$1" stable 365,286,1 sleep:3 stable; }
load() { d 135,112,1 sleep:2 stable drag:3:150,48:130,78 sleep:8 stable 135,112,1 sleep:6 stable 160,120,1 sleep:3 stable 330,268,1 $BS "@$1" sleep:2 stable 150,286,1 sleep:8 stable; }
attr() { d 672,$1,1 sleep:1 BackSpace BackSpace BackSpace BackSpace Delete Delete Delete Delete "@$2" Return sleep:2; }
field() { d 562,$1,1 sleep:1 BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace Delete Delete Delete Delete Delete Delete "@$2" Return sleep:1; }
selall() { d 135,112,1 sleep:2 stable drag:3:225,48:260,108 sleep:3 stable; }
# try NAME X Y : selection as it is; click icon, picture, drag, picture, right click, picture, save
try() { d $2,$3,1 sleep:4 stable shot:$1-a; d drag:1:400,300:520,250 sleep:3 stable shot:$1-b; d 520,250,3 sleep:3 stable shot:$1-c; saveas $1.4d; }
pick() { d 135,112,1 sleep:2 stable 597,323,1 sleep:4 stable; }
# point NAME X Y PX PY : click icon, click at PX,PY, right click, save
point() { d $2,$3,1 sleep:4 stable shot:$1-a; d $4,$5,1 sleep:4 stable shot:$1-b; d 450,450,3 sleep:3 stable shot:$1-c; saveas $1.4d; }
