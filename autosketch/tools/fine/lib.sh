# type one absolute point into the open coordinate box
p(){ t "$1"; k Tab; t "$2"; k Return; sleep .3; }
# with a Save As box open: replace the name and save
sv(){ c 500 456; k Home; k shift+End; t "$1"; k Return; sleep 1.8; }
sa(){ k alt+f; k a; sleep 2; sv "C:\\t\\$1"; }
# open a fresh copy of base.skf and select its line
ob(){ k Escape; k ctrl+o; sleep 2; sv 'C:\t\base.skf'; sleep 2; c 400 648; sleep 1; }
obn(){ k Escape; k ctrl+o; sleep 2; sv 'C:\t\base.skf'; sleep 2; }
do_(){ k ctrl+q; sleep 3; }
# empty drawing with base.skf settings; end tool
nw(){ obn; c 400 648; k Delete; sleep .5; }
end(){ k Escape; sleep .5; k Escape; sleep .5; }
# text tool at (1,1); $1 height, $2 angle
tx(){ nw; k alt+d; k t; c 200 118; k Home; k shift+End; t "$1"; k Tab; c 297 118; k Home; k shift+End; t "$2"; k Tab; k a; p 1 1; sleep 1; t TEST; k Return; sleep 1; end; }
# rectangle with pattern mode typed as $1
pm(){ nw; k alt+t; k g; sleep 3; c 333 192; sleep 1; c 590 256; t "$1"; k Tab; c 573 579; sleep 2; k alt+d; k g; k r; k a; p 1 1; p 5 3; end; }
title(){ xdotool getwindowname $(xdotool search --name '^AutoSketch' | head -1); }
pic(){ xdotool mousemove 1010 760; sleep .4; import -window root -crop 470x520+245+190 +repage +dither -colors 48 PNG8:$W/pics/$1.png; }
picw(){ xdotool mousemove 1010 760; sleep .4; import -window root -crop 927x526+16+182 +repage +dither -colors 48 PNG8:$W/pics/$1.png; }
# open a saved file, check the title bar, take the picture, close the window
op(){ k Escape; k ctrl+o; sleep 1.5; sv "C:\\t\\$1.${2:-skf}"; sleep 2; T=$(title); case "$T" in *"[$1.${2:-skf}"*) echo "OK $1 :: $T";; *) echo "BAD $1 :: $T";; esac; }
# new empty drawing, then a tool: letter of the Draw submenu and the item's screen position
tool(){ nw; k alt+d; k $1; sleep .6; c $2 $3; sleep .5; }
# absolute points
boxa(){ xdotool search --onlyvisible --name "Enter 2D" >/dev/null 2>&1 || { k a; sleep .5; }; }
pts(){ boxa; for q in "$@"; do p ${q%,*} ${q#*,}; done; }
ck(){ T=$(title); case "$T" in *"[$1."*) echo "saved $1";; *) echo "BAD $1 :: $T"; shot bad; exit 1;; esac; }
done_(){ end; sa $1.skf; ck $1; ${2:-pic} $1; cl; }
# copy finished ones
field(){ c $1 $2; k Home; k shift+End; t "$3"; k Tab; }
# text tool: height angle
txt(){ nw; k alt+d; k t; sleep .5; field 202 119 "$1"; field 293 119 "$2"; k Escape; sleep .5; k alt+d; k t; sleep .6; }
at(){ boxa; p $1 $2; sleep .8; }
say(){ t "$1"; k Return; sleep .6; }
just(){ c 362 119; sleep .5; c 370 $1; sleep .4; }
font(){ c 136 119; sleep .6; c 60 $1; sleep .5; }
again(){ k Escape; sleep .5; k alt+d; k t; sleep .6; }
dim(){ k alt+d; k d; sleep .6; c 380 $1; sleep .6; }
circ(){ nw; k alt+d; k c; k c; pts 3,3 4,3; end; }
# screen position of a drawing point (whole inches)
at_screen(){ c $((289+452*$1/10)) $((688-452*$2/10)); sleep .5; }
cl(){ k alt+f; k c; sleep .8; }
# throw away the current unsaved window
drop(){ k Escape; k Escape; k alt+f; k c; sleep 1; k n; sleep .8; }
# L-shaped part: a circle r0.5 at (2,2) and a line (2,2)-(3,2); leaves all selected
part(){ nw; k alt+d; k l; sleep .5; c 369 74; sleep .5; pts 2,2 3,2 2,2 2,2.5; k Escape; sleep .4; k Escape; sleep .4; k ctrl+a; sleep .6; }
opn(){ k Escape; k ctrl+o; sleep 1.5; sv "C:\\t\\$1.skf"; sleep 1.5; }
sym(){ opn symbol-base; k alt+d; k y; sleep .5; c 365 375; sleep 1; }
mk(){ part; k alt+d; k y; sleep .5; c 375 349; sleep 1.5; t ELL; k Return; sleep 3; p 2 2; sleep 2; k Delete; sleep .8; }
ins(){ k alt+d; k y; sleep .5; c 365 375; sleep 1; }
reins(){ k Escape; sleep .4; ins; }
sel_tr(){ k Escape; k Escape; k ctrl+a; sleep .5; k alt+e; sleep .5; c 92 305; c $1 $2; sleep .8; }
fld(){ c $1 $2; k Home; k shift+End; t "$3"; k Return; sleep .8; }
# save the current window under a name, keep it open
sav(){ k Escape; k Escape; sa $1.skf; ck $1; ${2:-pic} $1; k ctrl+a; sleep .6; }
line1(){ obn; c 400 643; sleep .5; }
tr_(){ k alt+e; sleep .5; c 92 305; c $1 $2; sleep .8; }
gopt(){ k alt+t; k g; sleep 2.5; }
combo(){ c 590 $1; t "$2"; k Tab; }
ok(){ c 573 579; sleep 2; }
rct(){ k alt+d; k g; sleep .5; c 375 160; sleep .5; pts "$@"; end; }
dr(){ k alt+d; k $1; sleep .5; c $2 $3; sleep .5; }
# export the open drawing: name, number of steps down the type list (1 DWF 2 CAD 3 POR 4 WMF)
ex(){ k alt+f; k a; sleep 1.5; c 500 456; k Home; k shift+End; t "C:\\t\\x\\$1"; k Tab; for i in $(seq $2); do k Down; done; k Return; sleep 2; }
# verification pass: open the released copy, check the title, picture into pics2
vo(){ k Escape; k ctrl+o; sleep 1.5; sv "C:\\t\\v\\$1.${2:-skf}"; sleep 1.5; T=$(title); case "$T" in *"[$1.${2:-skf}"*) echo "OK $1.${2:-skf}";; *) echo "BAD $1.${2:-skf} :: $T"; shot bad_$1; k Return; k Escape; k Escape; return;; esac
  n=$1; [ ${2:-skf} != skf ] && n=$1-${2}
  case $1 in line-negative|line-large|rect-negative|many-200-lines|dim-vertical) k alt+v; sleep .4; c 113 217; sleep 1.5; xdotool mousemove 1010 760; sleep .4; import -window root -crop 927x526+16+182 +repage +dither -colors 48 PNG8:$W/pics2/$n.png;; *) xdotool mousemove 1010 760; sleep .4; import -window root -crop 470x520+245+190 +repage +dither -colors 48 PNG8:$W/pics2/$n.png;; esac; cl; }
