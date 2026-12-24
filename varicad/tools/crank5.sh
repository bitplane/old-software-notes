. ~/tmp/varicad-learn/lib.sh
date +%T; E0; m c:add w:.8 p3:100,14,25 w:.5 p3:0,-20,30 w:.8; s a; E0
m c:hol wait:Hole w:.6 in:Hole:395,45 F:16,40,5 in:Hole:112,289 w:1 p3:0,-20,30 w:.6 at:0,0,0 ins; E0; date +%T; s c
# handle: turned from an outline
m c:2d w:.5; line2 100,50 100,56 106,60 150,63 162,58 162,50; m c:3d w:.5 c:rso w:.8 s2:102,57.3 w:.5 m:900,600 k:Return w:.8 s2:100,50 w:.8 at:100,0,26 rot:v:-90; s d; m ins; date +%T; m c:vis; s e
allx mo
