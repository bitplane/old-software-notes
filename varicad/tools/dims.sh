. ~/tmp/varicad-learn/lib.sh
m "in:Tolerance:128,46" F:+0.1,-0.2 w:.2 "in:Tolerance:36,99" w:.7; s tolk; m s2:100,35 w:.5; E0
m c:hsd w:.5 s2:250,50 s2:300,50 s2:275,30 w:.4; E0; s dims
out2 flat-dimensions
fresh; m c:2d w:1; m c:rect w:.4 q:50,50 q:100,90; E0; m c:rect w:.4 q:120,50 q:170,90; E0;  m c:rect w:.4 q:190,50 q:240,90; E0; m c:ccr w:.6 q:215,70 w:.5 t:10 k:Return; E0
m c:ahb w:1 up "in:Hatch Patterns:50,118" w:.7; s h1; m s2:50,75 w:.4; s h2; m s2:70,70 w:.4; s h3; m k:Return w:.6; s h4; E0
m c:aph w:1 up; s ph; m "in:Hatch Patterns:80,251" w:.6 s2:190,75 s2:195,85 w:.4 s2:225,70 w:.3; s ph2; m s2:221,70 w:.3 k:Return w:.6;  s ph3; E0
allx mo
