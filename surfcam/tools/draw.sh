# draw.sh NAME... - draw each dem-NAME from nothing in SURFCAM (top view, inches), save c:\n\NAME.dem, picture shots/d_NAME.png
cd ~/work/surfcam; export PATH=$PWD/tools:$PATH DISPLAY=:525; pz -r >/dev/null
line(){ m g:cle w:.3 P:$1 w:.2 P:$2 w:.3 k:Escape; }
arc(){ m g:ca k:r w:.4 t:$1 k:Tab t:$2 k:Tab t:$3 k:Return w:.4 P:$4 w:.3 k:Escape; }
cir(){ m g:ccr w:.3 t:$1 k:Return w:.3 P:$2 w:.2 k:Escape; }
fld(){ if [ $# = 2 ]; then set -- 300 $1 $2; fi; m $1,$2 w:.2; for i in 1 2 3 4 5 6; do xdotool key End BackSpace BackSpace; done; xdotool type --delay 40 -- "$3"; sleep .3; }
m k:Escape k:Escape new k:Escape w:.5
for n in "$@"; do m new; case $n in
 empty) ;;
 line|line-again) line 1,1,0 4,1,0;;
 line-red) m col:12; line 1,1,0 4,1,0; m col:15;;
 line-moved) line 1,1,0 4,2,0;;
 line-negative) line -1,-1,-1 -4,-1,-1; m g:df w:.4;;
 line-huge) line 0,0,0 1000000,250000,0; m g:df w:.4;;
 line-z) line 1,1,0 4,1,2.5;;
 point) m g:cp w:.3 P:1,2,3 w:.3 k:Escape;;
 circle) cir 1 3,3,0;;
 circle-r2) cir 2 3,3,0;;
 arc) arc 2 0 90 3,3,0;;
 arc-across0) arc 2 270 90 3,3,0;;
 rect) m g:clr w:.3 P:1,1,0 w:.2 P:5,3,0 w:.3 k:Escape;;
 line-layer3|line-layer-name) nm=TESTLAYER; [ $n = line-layer-name ] && nm=OTHER; m g:am w:2.5 t:$nm k:Tab t:3 k:Return w:.6 k:Escape k:Escape lay:3 w:.4; line 1,1,0 4,1,0; m k:Escape k:Escape g:as w:.8 shot:i_$n k:Escape k:Escape;;
 line-deleted) line 1,1,0 4,1,0; line 1,2,0 4,2,0; m g:l w:.5 pk:2,2 w:.6 k:Escape;;
 string) m g:cls w:.5 k:Return w:.5 P:1,1,0 P:3,1,0 P:3,2,0 P:5,4,1 k:d w:.5 k:Escape;;
 polyline|polyline-closed) m g:cls w:.5 482,292 w:.5 538,312 w:.4 k:Return w:.5 P:1,1,0 P:3,1,0 P:3,2,0 P:5,4,1; [ $n = polyline-closed ] && m P:1,1,0; m k:d w:.5 k:Escape;;
 text|text-big|text-angle|text-two-lines|text-red) [ $n = text-red ] && m col:12; m g:cxx w:.8 "t:SURFCAM TEST 123"; [ $n = text-two-lines ] && m k:Tab "t:second line"; [ $n = text-big ] && fld 332 0.5; [ $n = text-angle ] && { fld 332 0.2; fld 352 30; }; m k:Return w:.6 P:1,2,0 w:.5 k:Escape; [ $n = text-red ] && m col:15;;
 fillet2d|chamfer) line 1,1,0 4,1,0; line 4,1,0 4,4,0; k=cf; [ $n = chamfer ] && k=ch; m g:$k w:.6 pk:2,1 w:.4 pk:4,3 w:.8 k:Escape;;
 dim-radius|dim-diameter) cir 1 3,3,0; k=cxr; [ $n = dim-diameter ] && k=cxd; m g:$k w:.6 pk:4,3 w:.6 m:840,200 w:.3 840,200 w:.6 shot:i_$n k:Escape;;
 dim-angular) line 1,1,0 5,1,0; line 1,1,0 4,4,0; m g:cxg w:.6 pk:3,1 w:.4 pk:3,3 w:.6 shot:i_$n 500,450 w:.6 k:Escape;;
 leader) line 1,1,0 4,1,0; m g:cxe w:.8 t:NOTE k:Return w:.6 P:2,1,0 w:.5 500,400 w:.6 shot:i_$n k:Escape;;
 many) line 1,1,0 1.25,1,0; m k:Escape g:td w:.6 44,183 w:.8; fld 408 472 0.35 ; fld 408 492 0; fld 408 512 0; m k:Return w:.8 t:20 k:Return w:1.5 k:Escape k:Escape g:td w:.6 44,183 w:.8; fld 408 472 0; fld 408 492 0.35; fld 408 512 0; m k:Return w:.8 t:12 k:Return w:2 k:Escape k:Escape g:df w:2 ;;
 line-layer-hidden) line 1,2,0 4,2,0; m g:am w:2.5 t:TESTLAYER k:Tab t:3 k:Return w:.6 k:Escape k:Escape lay:3 w:.4; line 1,1,0 4,1,0; m lay:0 w:.4 k:Escape k:Escape g:asi w:.8 t:3 k:Tab t:3 k:Return w:.6 shot:i_$n k:d w:.6 k:Escape k:Escape g:dd w:1;;
 text-accent) m g:cxx w:.8 "t:Ünit café 90° ±½" k:Return w:.6 P:1,2,0 w:.5 k:Escape;;
 *) echo "?? $n"; continue;;
 esac
 m k:Escape k:Escape save:$n w:.4 m:1015,760 w:.2 shot:d_$n; ls box/pfx/drive_c/n/$n.dem >/dev/null && echo "ok $n $(stat -c %s box/pfx/drive_c/n/$n.dem)"; done
pz >/dev/null
