. ./lib2.sh
DD(){ echo "m:$(pt $1) w:.4 dn:$(pt $1) w:.2 m:$(pt $(add $1 $3)) w:.2 m:$(pt $2) w:.4 rl w:.6"; }
R k:Escape k:Escape $NW $OFF $(COL 170,170,165) shot:p0
date +%T
R $(B -8,-4,0 16,8,.5) $OFF $(B -8,-4,.5 16,.5,7.5) $(COL 235,225,200) w:.3 $(T open) $(DD -5,-3.5,2 4,-3.5,6 1,0,1) $(T arrow) $OFF $(B -7.5,3,.5 .5,.5,7.5) $(COL 60,90,70) k:shift+ctrl+d w:1.2 F:4,4.5,0,0 k:Return w:1 $OFF $(B -9,-5,8 18,10,.5) $(COL 150,50,40) $(GV 0,5,8 1.5) $(GV 0,5,8.5 1.5) $OFF $(B -6,-3,2 10,1.5,.25) $(COL 150,105,60) $OFF $(B -5.5,-2.5,.5 .5,.5,1.5) k:shift+ctrl+d w:1.2 F:3,4.25,0,0 k:Return w:1 $OFF $(SV 13-shelter.dw)
date +%T
R $(X3 13-shelter-3d.dxf) $(X2 13-shelter-2d.dxf) $(XP 13-shelter.pict) $(XQ 13-shelter.3dmf) shot:p1 $OFF $(COL 255,250,218)
get; echo done
