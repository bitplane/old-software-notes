# . lib.sh : helpers on top of x  (window maximised)
. $(dirname ${BASH_SOURCE[0]})/env.sh
# helpers for the testdata/fine drawings; Patch toolbar and menu positions at 1024x768
x(){ $W/scripts/x "$@"; }
field(){ x "k End" "k shift+Home" "t $1" "k Return" "w ${2:-2}"; }
saveas(){ x "k Escape" "c 14 37" "w 0.5" "c 38 108" "w 2"; field "C:\\t\\$1.hmp"; }
openf(){ x "k Escape" "c 14 37" "w 0.5" "c 32 74" "w 2"; field "C:\\t\\$1.hmp" 3; }
newdoc(){ x "k Escape" "c 14 37" "w 0.5" "c 30 57" "w 1.5"; }
quit(){ cont; alive && kill $(cat $W/sandbox.pid); sleep 2; }
start(){ quit; bash $W/scripts/up.sh; sleep 13; x "c 512 411" "w 7" "c 735 16" "w 1"; }
ins(){ x "c 132 41" "w 0.5" "m 150 58" "w 0.7" "c 333 $1" "w 1"; }  # 57 sphere 74 cyl 91 cone 108 c4 125 c8 142 box 159 plane 176 square 193 star
redraw(){ x "c 402 109" "w 1.2" "c 813 109" "w 1.2"; }
selall(){ x "k Escape" "c 83 37" "w 0.5" "c 83 50" "w 0.5"; }
model(){ x "k Escape" "c 128 37" "w 0.7" "c 147 $1" "w 1.5"; }   # 85 flipX 102 flipY 119 flipZ 145 invis 172 shift 188 align 205 trans 223 rot 240 scale 282 point 316 subdiv 333 delcurve 350 peak 367 round
fld(){ x "c 514 $1" "k End" "k shift+Home" "t $2"; }
dlg3(){ fld 336 $1; fld 378 $2; fld 419 $3; x "c 472 466" "w 1"; }
trans(){ model 205; dlg3 $1 $2 $3; }; rot(){ model 223; dlg3 $1 $2 $3; }; scl(){ model 240; dlg3 $1 $2 $3; }
# from BASE NAME cmd...   open BASE, run the step, save as NAME, picture
from(){ local b=$1 n=$2; shift 2; [ -f $W/wp/drive_c/t/$n.hmp ] && mv $W/wp/drive_c/t/$n.hmp $W/wp/drive_c/t_old/$n.$RANDOM; openf $b; "$@"; saveas $n; x "s m_$n"; echo "$n $(ls -l $W/wp/drive_c/t/$n.hmp 2>/dev/null | awk '{print $5}')"; }
sa(){ selall; "$@"; }
tick(){ x "c 856 $1" "w 1"; }
typ(){ x "c $1 $2" "k End" "k shift+Home" "t $3"; }
camset(){ x "k Escape" "c 440 109" "w 1" "c 470 226" "w 1.5"; typ 389 334 $1; typ 507 334 $2; typ 626 334 $3; typ 389 392 $4; typ 507 392 $5; typ 626 392 $6; typ 499 453 $7; x "c 454 491" "w 1.5"; }
showB(){ x "k Escape" "c 555 109" "w 1" "c 582 $1" "w 1.5"; }   # 158 surface
rename(){ x "c 960 380" "w 1.5"; typ 380 394 "$1"; x "c 592 397" "w 1"; }
colour(){ x "c 990 380" "w 1.5"; typ 714 456 $1; typ 714 480 $2; typ 714 502 $3; x "c 330 528" "w 1"; }
shiftmin(){ model 172; x "c 381 464" "w 0.5" "c 440 536" "w 1"; }
bounds(){ model 172; x "s b_$1" "k Escape" "w 0.5"; }
cpoint(){ model 282; dlg3 $1 $2 $3; }
tool(){ x "c $1 88" "w 0.7"; }   # 20 translate 111 select 157 selcurve 187 addpoint 261 weight 283 noise 389 delpoints 411 delcurve 433 deledge 463 peak 485 round 515 cp 537 cp2 560 resetcp
dr(){ x "drag $1 $2 $3 $4" "w 1"; }
new1(){ newdoc; x "k n" "w 1"; ins $1; }   # 57 sphere 74 cyl 91 cone 108 c4 125 c8 142 box 159 plane 176 square 193 star
up(){ start; x "c 158 58" "w 1"; }
box1(){ x "k Return" "w 0.5"; tool 111; dr "$@"; }
obj(){ x "c 863 110" "w 0.7"; }; lig(){ x "c 905 110" "w 0.7" "c 912 137" "w 0.7"; }
etc(){ obj; x "c 993 320" "w 1" "c $1 $2" "w 1.2"; }   # 880 341 show only, 893 384 edit only, 880 427 export only, 883 470 blend
mat(){ x "c 961 110" "w 0.7" "c 848 319" "w 1.2" "c 843 137" "w 1" "c 862 153" "w 1" "c 881 169" "w 1"; }  # new material, tree opened
tree3(){ x "c 961 110" "w 0.7" "c 843 137" "w 0.8" "c 862 153" "w 0.8" "c 881 169" "w 0.8"; }
expm(){ x "k Escape" "c 14 37" "w 0.7" "m 36 177" "w 1.2" "m 200 177" "w 0.5" "c 208 $1" "w 2"; }   # 177 mdl 194 x 211 dxf 279 megapov 296 mqo 313 pov 347 rib 364 spt 397 wrl 415 obj
arr(){ selall; x "k Escape" "c 47 37" "w 0.7" "c 61 160" "w 1" "c 47 37" "w 0.7" "c 61 228" "w 1.5"; typ 400 312 $1; typ 528 360 $2; typ 648 442 $3; x "c 456 491" "w 2"; }   # count, rotate Y, translate Z
assign(){ obj; x "c 849 662" "w 0.7" "c 992 688" "w 1.5" "s sel_$1" "k Return" "w 1.2"; }
ex(){ expm $1; case $3 in a) x "c 398 328" "w 0.3" "c 454 525" "w 1.5";; b) x "c 454 525" "w 1.5";; m) x "c 458 469" "w 1.5";; esac; field "C:\\t\\$2"; echo "$2 $(stat -c %s $W/wp/drive_c/t/$2 2>/dev/null)"; }
