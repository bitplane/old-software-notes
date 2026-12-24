cd ~/tmp/varicad-learn; export PATH=$PWD/tools:$PATH
al() { grep -aq fault wine.log && echo "dead $1" || echo "alive $1"; }
sheet() { o=$1; shift; ( cd shots; for f in "$@"; do convert $f.png -resize 50% _$f.png; done; montage $(for f in "$@"; do echo _$f.png; done) -tile 2x -geometry +2+2 $o.png ); }
opn() { m c:dop "wait:Open" w:1 "in:Open:210,218" "t:$1" w:.3 k:Return w:2; }
# exp TYPE NAME : 0 dwb 1 dxf 2 dwg 3 igs2d 4 igs3d 6 stp
exp() { m c:sva "wait:Save As" w:1.2 "in:Save As:210,218"; [ $1 -gt 0 ] && m k:Tab w:.3; for i in $(seq $1); do m k:Down; done; m "in:Save As:210,218" w:.2 k:End k:shift+Home "t:$2" w:.3 k:Return w:${3:-3}; }
# fresh: quit cleanly and start again with an empty unnamed file in 3D
quit() { m k:Escape w:.5 c:ext w:2; m wins | grep '"VariCAD "' >/dev/null && m k:Return w:2; sleep 1; [ "$(mine)" ] && { sleep 3; stop; }; true; }
fresh() { unset K; quit; go >/dev/null; m c:3d w:.7; }
crop() { convert shots/$1.png -crop $2 +repage shots/$3.png; }
# sol CMD "VALUES" X,Y,Z : one ready solid, placed by coordinates
sol() { local T F O; case $1 in prs) T=Box F=70,278 O=112,417;; cyl) T=Cylinder F=390,45 O=112,328;; con) T=Cone F=75,278 O=112,417;; tpy) T=Pyramid F=75,278 O=112,525;; pip) T=Pipe F=75,278 O=112,417;; cpi) T="Cone Pipe" F=75,278 O=112,444;; pel) T="Pipe Elbow" F=75,278 O=112,444;; elw) T="Solid Elbow" F=75,278 O=112,417;; hol) T=Hole F=395,45 O=112,289;; mil) T="Removed Volume" F=75,278 O=112,417;; grv) T=Groove F=75,278 O=112,444;; esac
 m c:$1 "wait:$T" w:.6 "in:$T:$F" "F:$2" w:.3 ${4:+"$4"} "in:$T:$O" w:1.2; [ "$3" ] && m at:$3 w:.4 m:500,700 k:Return w:1.3; true; }
# out NAME [2d] : exports, own file, picture
out() { m c:vis w:.6 c:zall w:1 shot:s_$1; exp 6 $1; exp 4 $1; [ "$2" ] && { m c:2d w:1; exp 3 $1-2d; exp 1 $1; exp 2 $1; m c:zall w:.7 shot:t_$1; [ "$2" = 3 ] && m c:3d w:1; }; exp 0 $1; al $1; ls -l w/$1.* | awk '{print $5,$9}' | paste -sd' '; }
# small NAME... : one small sheet of pictures, third size, with status line at full size below
small() { o=$1; shift; ( cd shots; for f in "$@"; do convert $f.png -crop 1440x870+0+90 +repage -resize 33% _a.png; convert $f.png -crop 480x20+0+940 +repage _b.png; convert _a.png _b.png -append _$f.png; done; montage $(for f in "$@"; do echo _$f.png; done) -tile 3x -geometry +2+2 $o.png ); }

Z2() { m c:vis w:.4 c:zwi w:.3 z2; export K=2; }
n=0; s() { n=$((n+1)); m up w:.3 shot:x$n; echo "$n $1 $(m wins | grep -v 'no name' | grep -v Snaps | sed 's/: (.*)  / /' | paste -sd';')"; }
E0() { m k:Escape k:Escape w:.4; }
# mpe N / mlt N then points
colr() { m c:mpe w:.7 "in:Colors:39,$((60+25*($1-1)))" w:.6; shift; for p in "$@"; do m s2:$p; done; m k:Return w:.5 k:Escape k:Escape; }
ltyp() { m c:mlt w:.7 "in:Line Type:42,$((60+26*($1-1)))" w:.6; shift; for p in "$@"; do m s2:$p; done; m k:Return w:.5 k:Escape k:Escape; }
line2() { m c:lin w:.4; for p in "$@"; do m q:$p; done; m endk k:Return w:.3; }
out2() { m c:zall w:.7 shot:t_$1; exp 3 $1-2d; exp 1 $1; exp 2 $1; exp 0 $1; al $1; ls -l w/$1.* w/$1-2d.* 2>/dev/null | awk '{print $5,$9}' | paste -sd' '; }
allx() { small $1 $(for i in $(seq $n); do echo x$i; done); }
holes() { sol prs 40,60,20 0,0,0; m c:vis w:.6
 m c:hol wait:Hole w:.6 in:Hole:14,265 w:.2 in:Hole:395,45 F:10,15,5,2 in:Hole:112,289 w:1.2 p3:0,10,40 w:.8 at:-15,10,20 rot:w:-90 ins; E0
 m c:hol wait:Hole w:.6 up in:Hole:83,265 w:.2 in:Hole:395,45 F:8,15,5,6,14 up shot:q2 in:Hole:112,289 w:1.2 p3:0,10,40 w:.8 at:15,10,20 ins; E0; m c:vis; }
# view CMD X,Y [hidden] : send a standard view to the flat side
view() { m c:3d w:.5 c:$1 w:.7 c:32e w:1.3; [ "$3" ] && m "in:3D View Export:12,197" w:.2; m "in:3D View Export:86,433" w:1.5 m:900,600 k:Return w:1.2 q:$2 w:.5 endk w:.8 "in:3D View Export:30,71" w:1 up "in:3D View Export:15,106" w:.2 "in:3D View Export:15,62" w:.2; m "in:3D View Export:88,137" w:1; }
