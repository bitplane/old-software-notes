cd ~/tmp/isoptikon-learn; export BOX=free PATH=$HOME/tmp/isoptikon-learn/tools:$PATH DISPLAY=:651
N(){ n=$1; shift; iso new off fill:no frame:navy textcol:black wid:2 style:0 "$@" off save:$n view:$n Emf D:-7.2,5.6:7.4,-5.9 w:.7 ex:$n.emf; }
fresh
N SHEET circle D:-1,0:1,0 off axes:red off sheet:w=900,h=600,ox=400,oy=300,xu=100,yu=40,xl=4,yl=1
fresh
iso new scr px:808,297 s:Stop s:Clear
S="L10 Circle Center (-4,0) (-3,0) ;/L20 Point Variable L10 ;/L30 Line (0,-5) (4,-5) ;/L40 Line Parallel L30 L20 ;/L50 Point Endpoint L40 P0 ;/L60 Circle Center L20 L50 ;/L70 Circle Center (2,0) (2,3) ;/L80 Point Intersection L60 L70 ;/L90 Line L20 L80 ;/L100 Point Center L90 ;"
iso new "script:$S" s:Set w:1.5 px:400,34 w:.3 save:LOCUS view:LOCUS
iso s:PLAY w:.6 px:400,34 save:LINKAGE view:LINKAGE px:1003,297 s:Close Emf D:-7.2,5.6:7.4,-5.9 w:.7 ex:LINKAGE.emf
N PICTURES circle D:-3,0:-1,0 Bmp D:-6,3:-2,1 w:.6 Select K:5,5 w:1 D:-4,2:3,3 w:.5 off Emf D:-6,-1:-2,-3 w:.6 off D:-4,-2:3,-3
iso new Import w:.8 "t:C:\\work\\P1.bmp" k:Return w:1 wide:sc1 off save:IMPORTED view:IMPORTED
echo done
