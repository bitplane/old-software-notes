# settings. Run in the box:  tools/box timeout 100 bash WORK/tools/NAME.sh
W=${W:-$HOME/work/autosketch-acorn}; N=${N:-263}; SHOP=${SHOP:?set SHOP to the workshop folder}
export DISPLAY=:$N
pid() { cat $W/emu.pid 2>/dev/null; }
resume() { p=$(pid); [ -n "$p" ] && kill -CONT -- -$p 2>/dev/null; true; }
pause()  { p=$(pid); [ -n "$p" ] && kill -STOP -- -$p 2>/dev/null; true; }
a() { python3 $W/tools/a.py "$@"; }
# menu shortcuts: draw N = Nth entry (from 0, separators count) of that menu
m() { a c:$1,23 w:.4 c:$2,$((31+8*$3)) w:${4:-.8}; }
draw()   { m 24 40 $1; };  change() { m 88 100 $1; }; view() { m 152 165 $1; }; assist() { m 215 230 $1; }
settings() { m 296 300 $1; }; meas() { m 380 385 $1; }; file_() { m 447 465 $1 ${2:-1.5}; }
grab() { a s:$1; }
sheet() { o=$1; shift; (cd shots; montage -label '' "$@" -crop 640x480+0+20 +repage -tile 3x -geometry 640x480+3+3 $o.png); }
# drawing coordinates (units, snap on, default limits): 360/7 pixels per unit, origin at 0,491
p() { python3 -c "print('c:%d,%d'%(round($1*360/7),round(491-$2*360/7)))"; }
pts() { while [ $# -ge 2 ]; do a $(p $1 $2); shift 2; done; }
saveas() { file_ 4 .6; a c:360,255 t:$1 k:Return w:.5 c:256,271 w:1.8; }
mkdxf() { file_ 6 .6; a c:256,271 w:1.8; }
rec() { a s:$1; saveas $1; mkdxf; }
new() { file_ 0 .8; assist 4; }
ok() { a c:$1 k:Escape w:.3; }
L() { draw 5; pts 1 1 5 4; }
export SPEED=10
nm() { a c:360,255; SPEED=1 a t:$1 k:Return w:.5 c:256,271 w:${2:-2}; }
