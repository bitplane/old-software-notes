. ~/tmp/varicad-learn/lib.sh
date +%T; view vfr 220,200; view vto 220,120; m c:2d w:.6; s a; date +%T
m c:ddi w:.5 s2:228,200 w:.3 s2:235,232 w:.5; E0; s b; m c:rdi w:.5 s2:200,200 w:.3 s2:190,225 w:.4; E0
m c:hdi w:.5 q:220,200 q:320,200 w:.4 endk s2:270,165 w:.5; E0; s c
m c:tex w:.6 q:220,60 w:.6 "t:CRANK, CAST IRON, 1 OFF" k:Return w:.4; E0; s d; date +%T; m c:3d
out crank 2d
allx mo
