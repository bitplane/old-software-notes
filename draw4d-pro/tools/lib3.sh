J=$HOME/work/draw4d-pro/amiga
S=$J/shots
d() { python3 $J/d3.py 161 "$@"; }
BS="BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace Delete Delete Delete Delete Delete Delete Delete Delete Delete Delete Delete Delete Delete Delete Delete Delete"
saveas() { d drag:3:150,48:130,108 sleep:2 160,130,1 sleep:1 330,268,1 $BS "@$1" 365,286,1 sleep:2; dis; }
load() { python3 $HOME/work/draw4d-pro/load.py "$1"; }
selall() { d drag:3:225,48:260,108 sleep:2; }
pt() { python3 -I $HOME/work/draw4d-pro/pt.py $HOME/work/draw4d-pro/amiga/results/$1; }
sheet() { o=$1; shift; f=(); for n in "$@"; do f+=(-label "$n" "$S/$n.png[920x530+50+40]"); done; montage "${f[@]}" -tile 3x -geometry 460x265+3+3 $S/$o.png; }
op() { load base.4d; selall; d $2,$3,1 sleep:3 shot:$1-a drag:1:400,300:520,250 sleep:2 shot:$1-b 520,250,3 sleep:2 shot:$1-c; saveas u$1.4d; pt u$1.4d; }
dis() { python3 $HOME/work/draw4d-pro/dismiss.py; }
op() { dis; load base.4d; selall; d $2,$3,1 sleep:3 shot:$1-a; dis; d drag:1:400,300:520,250 sleep:2 shot:$1-b 520,250,3 sleep:2 shot:$1-c; dis; saveas u$1.4d; pt u$1.4d; }
KK="BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace Delete Delete Delete Delete Delete Delete Delete Delete"
xyz() { d 210,525,1 $KK "@$1" Return 210,544,1 $KK "@$2" Return 210,563,1 $KK "@$3" Return sleep:1; }
