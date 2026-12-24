. ~/tmp/varicad-learn/lib.sh
date +%T; m c:add w:.8 p3:0,20,30 w:.4 p3:55,10,21 w:.8; s a; m p3:0,20,30 w:.4 p3:100,14,25 w:.8; E0; s b
m c:hol wait:Hole w:.6 in:Hole:395,45 F:16,40,5 in:Hole:112,289 w:1 p3:0,20,30 w:.6 at:0,0,0 rot:v:-90 ins; E0; date +%T; s c
m c:hol wait:Hole w:.6 in:Hole:395,45 F:10,30,5 in:Hole:112,289 w:1 p3:100,14,25 w:.6 at:100,0,5 ins; E0;  date +%T; s d
m c:rn3 w:1 p3:55,10,21 w:.5 up; s e;  m wins | grep -v 'no name' | cut -c1-100
allx mo
