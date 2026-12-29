#!/bin/bash
# tools/box bash drive.sh CMD...          (D=display, W=work folder; defaults 147 and ~/work/cad-m-c64)
#  k:KEY tap host key      t:TEXT type        h:KEY:SEC hold key    w:SEC wait    warp    quit    s:NAME screenshot
#  j:DIR[:SEC] joystick (port 2): up down left right fire, joined with +      fire[:SEC]
#  a:NAME        MENU #1: choose enter|putpnt|slide|menu2|cursor|rotate|coords|mag|clockws
#  h1:NAME:DIR:SEC[,DIR:SEC...]  MENU #1: hold fire on cursor|slide|rotate|mag|clockws and push DIR
#  xyz:X,Y,Z     COORDS: put the + cursor there      pt:X,Y,Z   the same and PUT PNT
#  save:NAME savrep:NAME load:NAME merge:NAME   DISC menu operation from MENU #1
#  m2:NAME       MENU #2 by name, e.g. m2:drag (see the table below)   go2:NAME  only move onto it
export DISPLAY=:${D:-147}; W=${W:-$HOME/work/cad-m-c64}
win=$(xdotool search --name 'VICE \(C64SC\)' | tail -1); xdotool windowfocus $win
tap(){ xdotool keydown "$1"; sleep 0.16; xdotool keyup "$1"; sleep 0.24; }
shf(){ xdotool keydown Shift_L; sleep 0.1; tap "$1"; xdotool keyup Shift_L; sleep 0.2; }
jk(){ case $1 in up) echo KP_Divide;; down) echo KP_Multiply;; left) echo KP_Subtract;; right) echo KP_Add;; fire) echo KP_Enter;; *) echo "bad dir $1" >&2; exit 2;; esac; }
down_(){ for d in ${1//+/ }; do xdotool keydown $(jk $d); done; }
up_(){ for d in ${1//+/ }; do xdotool keyup $(jk $d); done; }
joy(){ down_ $1; sleep $2; up_ $1; sleep ${3:-0.3}; }
step(){ local i; for ((i=0;i<$2;i++)); do joy $1 0.14 0.16; done; }
m1dir(){ case $1 in enter) echo up+left;; putpnt) echo left;; slide) echo down+left;; menu2) echo up;; cursor) echo "";;
  rotate) echo down;; coords) echo up+right;; mag) echo right;; clockws) echo down+right;; *) echo "no item $1" >&2; exit 2;; esac; }
# MENU #2: column 0-4, row counted from the top (t) or from the bottom (b); the cursor stops at the edges
m2pos(){ case $1 in
  tcoor) echo 0 t 0;; fcoor) echo 0 t 1;; f0coor) echo 0 t 2;; plus) echo 0 t 3;; oand) echo 0 t 4;; oonly) echo 0 t 5;;
  minus) echo 0 t 6;; center) echo 0 t 7;; follow) echo 0 t 8;; exit) echo 0 b 1;; exclr) echo 0 b 0;;
  drag) echo 1 t 0;; box) echo 1 t 1;; tip) echo 1 t 2;; strtch) echo 1 t 3;; circle) echo 1 t 4;; grow) echo 1 t 5;;
  cube) echo 1 t 6;; move1) echo 1 t 7;; all) echo 1 t 8;; duplct) echo 1 t 9;; enclos) echo 1 t 10;;
  addpnt) echo 2 t 0;; delpnt) echo 2 t 1;; delpln) echo 2 t 2;; col1) echo 2 t 3;; col2) echo 2 t 4;; col3) echo 2 t 5;;
  colchg) echo 2 b 4;; face1) echo 2 b 3;; face2) echo 2 b 2;; abface) echo 2 b 1;;
  d0) echo 3 t 0;; d1) echo 3 t 1;; d2) echo 3 t 2;; d3) echo 3 t 3;; bndry) echo 3 t 4;; pers0) echo 3 t 5;; pers1) echo 3 t 6;;
  pers2) echo 3 t 7;; pers3) echo 3 b 3;; show) echo 3 b 2;; dots) echo 3 b 1;; hide) echo 3 b 0;;
  deflt) echo 4 t 0;; left) echo 4 t 1;; right) echo 4 t 2;; top) echo 4 t 3;; under) echo 4 t 4;; back) echo 4 t 5;; front) echo 4 t 6;;
  menu3) echo 4 b 3;; disc) echo 4 b 2;; new) echo 4 b 1;; fdrag) echo 4 b 0;;
  *) echo "no item $1" >&2; exit 2;; esac; }
m2go(){ read -r c from r <<<"$(m2pos $1)"; step left 5
  if [ $from = t ]; then step up 13; step right $c; step down $r; else step down 13; step right $c; step up $r; fi; }
num(){ printf '%+06d' "$1"; }
xyz(){ IFS=, read -r x y z <<<"$1"; joy up+right 0.15; joy fire 0.2 1
  local s="$(num $x)$(num $y)$(num $z)" i c; for ((i=0;i<${#s};i++)); do c=${s:i:1}; case $c in -) c=minus;; +) c=plus;; esac; tap $c; done; tap Return; sleep 1; }
for a in "$@"; do case $a in
  k:*) tap "${a#k:}";;
  t:*) s=${a#t:}; for ((i=0;i<${#s};i++)); do c=${s:i:1}; case $c in ' ') c=space;; .) c=period;; ,) c=comma;; -) c=minus;; +) c=plus;; '&') c=ampersand;; esac; [ "$c" = '"' ] && c=quotedbl; [ "$c" = : ] && c=colon; case $c in quotedbl) shf quotedbl;; colon) shf colon;; *) tap $c;; esac; done;;
  h:*) IFS=: read -r _ key sec <<<"$a"; xdotool keydown $key; sleep $sec; xdotool keyup $key; sleep 0.3;;
  j:*) IFS=: read -r _ dir sec <<<"$a"; joy $dir ${sec:-0.1};;
  fire*) sec=${a#fire}; sec=${sec#:}; joy fire ${sec:-0.2} 1;;
  a:*) d=$(m1dir ${a#a:}); [ -n "$d" ] && joy $d 0.15; joy fire 0.2 1;;
  h1:*) IFS=: read -r _ name rest <<<"$a"; d=$(m1dir $name); [ -n "$d" ] && joy $d 0.15; down_ fire; sleep 0.3
        IFS=, read -ra mv <<<"$rest"; for m in "${mv[@]}"; do IFS=: read -r dir sec <<<"$m"; joy $dir $sec 0.3; done; up_ fire; sleep 1;;
  xyz:*) xyz ${a#xyz:};;                                      # MENU #1 COORDS: move the + cursor
  sel:*) bash "$0" m2:minus w:1; xyz ${a#sel:}; bash "$0" m2:oand w:1 a:putpnt w:2;;      # select the polygon that has a point at X,Y,Z (it flashes)
  pt:*) xyz ${a#pt:}; joy left 0.15; joy fire 0.2 1.2;;       # ... and PUT PNT there
  m2:*) tap Return; sleep 0.5; joy up 0.15; joy fire 0.2 1; m2go ${a#m2:}; joy fire 0.2 1;;   # from MENU #1
  go2:*) m2go ${a#go2:};;
  disk:*) case ${a#disk:} in load) c=0 r=0;; save) c=0 r=1;; scratch) c=1 r=0;; savrep) c=1 r=1;; return) c=2 r=0;; merge) c=3 r=0;;
            directy) c=4 r=0;; newdisc) c=4 r=1;; *) echo "no item $a" >&2; exit 2;; esac                      # DISC menu (must be open)
          step left 6; step up 2; step right $c; step down $r; joy fire 0.2 1.5;;
  save:*|savrep:*|load:*|merge:*) op=${a%%:*}; n=${a#*:}; while [ ${#n} -lt 10 ]; do n="$n "; done      # spaces wipe an older, longer name
          bash "$0" m2:disc w:1 disk:$op "t:$n" k:Return w:9 k:Return w:2;;
  m3:*) case ${a#m3:} in d[0-5]) c=0 r=${a#m3:d};; r8448) c=1 r=0;; r16896) c=1 r=1;; r33792) c=1 r=2;; r67584) c=1 r=3;; newcol) c=1 r=4;; notes) c=1 r=5;; esac   # MENU #3 must be open
          step left 3; step up 7; step right $c; step down $r; joy fire 0.2 1;;
  new) tap Return; sleep 0.5; joy up 0.15; joy fire 0.2 1; m2go new; joy fire 1.8 4;;     # MENU #2 NEW, fire held
  w:*) sleep ${a#w:};;
  warp) xdotool keydown Alt_L key w keyup Alt_L; sleep 0.3;;
  quit) xdotool keydown Alt_L key q keyup Alt_L; sleep 2;;
  s:*) mkdir -p $W/shots; import -window $win -crop 720x544+0+0 +repage $W/shots/${a#s:}.png;;
  *) echo "unknown $a" >&2; exit 2;;
esac; done
