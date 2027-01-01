# fine-lib.sh: helpers used for testdata/fine (source inside the box; display :488, maximized 1280x960). newp NAME, circle, box, arc, pt, base, newlayer, mkblock, ins, all.
W=~/work/terramodel; export DISPLAY=:488; S=$W/shots
x(){ for a in "$@"; do set -- $a; op=$1; rest=${a#* }
 case $op in
  c) xdotool mousemove $2 $3 sleep .15 click 1;;
  d) xdotool mousemove $2 $3 sleep .15 click --repeat 2 --delay 80 1;;
  r) xdotool mousemove $2 $3 sleep .15 click 3;;
  m) xdotool mousemove $2 $3;;
  k) xdotool key $rest;;
  t) xdotool type --delay 40 -- "$rest";;
  w) sleep $2;;
 esac; sleep .25; done; }
sh_(){ import -window root $S/$1.png; }
cont(){ python3 -B -I $W/tools/sig.py cont $W >/dev/null; }
pause(){ python3 -B -I $W/tools/sig.py stop $W >/dev/null; }
cl(){ x "k Escape" "w 0.6" "c 290 925" "k ctrl+a" "t $1" "k Return" "w ${2:-1.5}"; }   # type on the command line
fname(){ x "c 200 877" "w 0.5" "k End" "k shift+Home" "t C:\\d\\$1" "w 0.5" "k Return"; }
sav(){ x "k Escape" "w 1" "c 31 37" "w 2" "c 60 108" "w 5"; fname $1; x "w 4"; }
opn(){ x "k Escape" "w 1" "c 31 37" "w 2" "c 45 74" "w 5"; fname $1; x "w ${2:-6}"; }
newp(){ x "k Escape" "w 1" "c 31 37" "w 3" "c 45 57" "w 5" "c 642 513" "w 5"; fname $1; x "w 6"; }
pline(){ x "k Escape" "w 0.6" "c 134 37" "w 1" "m 152 111" "w 1" "c 300 $1" "w 2"; }
newp(){ x "k Escape" "w 0.6" "c 31 37" "w 1.5" "c 45 57" "w 3" "c 642 513" "w 2"; fname $1.pro; x "w 4.5"; }
fin(){ x "k Escape" "w 0.6"; cl a 1.5; cl sa 2; sh_ $1; }          # zoom all, save, picture of what was drawn
t(){ for p in "$@"; do x "t $p" "k Return" "w 0.8"; done; }        # type points into the active command
fld(){ x "c $1 923" "w 0.3" "k ctrl+a" "t $2" "w 0.3"; }
circle(){ cl ci; fld 140 $1; fld 286 $2; x "k Return" "w 1.5"; }
box(){ pline 126; fld 132 $1; fld 320 $2; x "k Return" "w 1.5"; }
pt(){ cl po; fld 60 $1; [ -n "$3" ] && fld 360 $3; [ -n "$2" ] && fld 473 $2; x "c 543 923" "w 1"; }
arc(){ pline 160; fld 106 $1; fld 228 $2; fld 364 $3; [ -n "$4" ] && x "c 420 923" "w 1" "c $4" "w 1"; x "c 462 923" "w 1.5"; }
sp(){ x "t $1" "k Return" "w 1.2" "k Return" "w 1.2"; }   # set point: the second Return closes "Creating a point"
all(){ x "r 1000 300" "w 1" "c 1120 358" "w 1" "c 5 80" "w 0.5" "c 1275 845" "w 1"; }   # select by window: everything
newlayer(){ x "c 205 59" "w 1.5" "c 245 304" "w 1.5" "c 300 304" "t $1" "w 0.5"; [ -n "$2" ] && eval "$2"; x "c 592 344" "w 1" "c 118 304" "w 1.5"; }
curlayer(){ x "c 205 59" "w 1.5"; }
lyr0(){ x "c 205 59" "w 1.5" "c 100 134" "w 0.5" "c 118 304" "w 1.5"; }   # make layer 0 current
two(){ cl pl; t 1000,2000 1100,2200; x "k Escape" "w 0.5"; newlayer WALLS; cl pl; t 1000,2200 1100,2000; x "k Escape" "w 0.5"; }
lset(){ cl ls 2; x "c 114 700" "w 0.5"; eval "$1"; x "w 0.5" "c 274 932" "w 2"; }
base(){ cl pl; t 1000,2000 1100,2200; x "k Escape" "w 0.5"; cl a 1.5; }
mm(){ x "k Escape" "w 0.5" "c 300 37" "w 1" "c 300 $1" "w 1.5"; }   # Modify menu item
spline(){ mm 196; all; x "c $1 923" "w 0.5" "c 460 923" "w 1.5" "k Escape" "w 1"; }
mkblock(){ pline 126; fld 132 1000,2000; fld 320 1010,2010; x "k Return" "w 1.5" "k Escape" "w 0.5"; cl pl; t 1000,2000 1010,2003; x "k Escape" "w 0.5"; circle 1005,2005 5; x "k Escape"; cl a 1.5; cl block; all; x "c 370 923" "k ctrl+a" "t 1000,2000" "k Tab" "w 0.5" "c 460 923" "w 2" "t SQC" "k Return" "w 1.5" "c 524 923" "w 2" "k Escape" "w 1"; }
blkmode(){ cl block; x "c 98 923" "w 1" "c 30 $1" "w 1.5"; }   # 824 Settings, 842 Insert
marks(){ cl po; t 990,1990 1020,2060; x "k Escape" "w 0.5"; }
ins(){ blkmode 842; x "c 428 923" "w 1.5"; fld 110 $1; x "k Tab" "w 0.5"; [ -n "$2" ] && fld 253 $2; [ -n "$3" ] && fld 350 $3; sh_ p_insbar; x "c 524 923" "w 2" "k Escape" "w 1"; }
bset(){ blkmode 815; x "c 180 923" "w 1.5" "c 208 838" "k ctrl+a" "t $1" "c 288 838" "k ctrl+a" "t $2" "c 208 862" "k ctrl+a" "t $3" "w 0.5"; sh_ p_bset; x "c 228 936" "w 1.5" "k Escape" "w 1"; }
scaleinst(){ cl sc; x "c 728 460" "w 1"; x "c 230 923" "k ctrl+a" "t 1000,2030" "k Tab" "w 0.4" "t $1" "k Tab" "w 0.4" "t $2" "w 0.4"; sh_ p_sc_$3; x "c 474 923" "w 2" "k Escape" "w 1"; }
