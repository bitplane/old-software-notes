# parts.sh - the film's pieces, one function for each line of the script
FF() { M 118,923 f:${1%@*} w:.15 k:Tab w:.15 f:${1#*@} w:.3 k:Return w:.4; }      # length and angle in the bar below
a2() { M 222,92 w:1 150,223 w:.6; }                                                       # walls; the 4" one
a3() { M $(pt 0,0) w:.5 m:$(pt 1500,-400) w:1.6 118,923 f:3652 w:2.8 k:Tab w:.15 f:0 w:.5 k:Return w:.9 m:$(pt 2600,900) w:.4; }
b1() { FF 2502@90; FF 3652@180; FF 2502@270; M m:$(pt 1500,-500) w:.4; }
b2() { M 222,92 w:.7 $(pt 2100,0) w:.4 m:$(pt 2100,1200) w:.3 $(pt 2100,2450) w:.4; local p=$(pt 2500,1500); M r:$p w:.4 $((${p%,*}+35)),$((${p#*,}+12)) w:.4; }
c1() { M 247,92 w:.7 293,164 w:.5 54,306 w:.7 150,255 w:.8; }
c2() { M m:$(pt 1600,500) w:.3 m:$(pt 1600,260) w:.1; J 1600,40; M w:.8 $(pt 1600,40) w:.6 m:$(pt 3900,1200) w:.2; J 3640,1200; M w:.6 $(pt 3640,1200) w:.6 k:Escape w:.3 m:$(pt 3000,-500); }
kind() { M $1,92 w:1 293,164 w:.4 k:Home w:.2; local q; for ((q=1;q<$2;q++)); do M k:Down; done; M k:Return w:.8; }
d1() { kind 463 1; M 150,255 w:.7 m:$(pt 812,1500) w:.3 m:$(pt 812,2250) w:.6 $(pt 812,2250) w:.5; }
d2() { kind 463 10; M 150,223 w:.5 m:$(pt 500,480) w:.2 m:$(pt 150,480) w:.5 $(pt 150,480) w:.5; }
d3() { kind 463 6; M 150,207 w:.5 m:$(pt 700,1180) w:.2 m:$(pt 150,1180) w:.5 $(pt 150,1180) w:.5 m:$(pt 2000,-500) k:Escape w:.3; }
d4() { kind 507 7; M 150,239 w:.5 m:$(pt 700,1180) w:.2 m:$(pt 300,1180) w:.1; J 60,1180; M w:.5 $(pt 60,1180) w:.5 k:Escape w:.3; }
view2() { CX=396.0; CY=574.0; S=5.653; }      # the first door that stands outside makes scroll bars, and the picture shrinks a little
e1() { kind 353 2; M 262,534 "wait:Round Prop" w:.3 560,386 w:.1 "f:Turning circle 1525" w:.3 551,337 w:.4 631,457 w:.3 "d:681,366" k:ctrl+a t:1525 k:Tab w:.3 "d:681,427" k:ctrl+a t:5 k:Tab w:.4; }
e2() { M 486,337 w:.4 757,400 "wait:Color" w:.3 725,443 w:.3 648,625 w:.4 592,652 w:.8; }
e3() { M m:$(pt 1500,-900) w:.5 m:$(pt 1300,800) w:.8 m:$(pt 1250,1000) w:.6 m:$(pt 1350,700) w:.6 m:$(pt 1300,-900) w:.4 k:Escape w:.3; }
f1() { M $(pt 2100,1200) w:.8; local a=$(pt 2100,1200) b=$(pt 2300,1200) c=$(pt 2700,1200); M drag:$a:$b:$c w:.9 m:$(pt 2200,-500) k:Escape w:.4; }
SV() { M 130,$1 w:.2 f:$2 w:.2 k:Tab w:.9; }                                       # a camera number: row, value
h1() { M 98,897 w:1.8 drag:158,354:125,310:88,262 w:1.2; }
h2() { SV 594 1200; }
h3() { SV 545 90; M m:1255,520 w:1; }
i1() { M 1255,380 w:.6 k:ctrl+f "wait:Mirrors Prop" w:.3 551,337 w:.5 "d:696,555" w:.2 f:900 w:.6 595,652 w:.8 m:1000,250 k:Escape w:.8; }
i2() { SV 569 75; M m:900,820 w:1; }
i3() { M m:905,520 w:1; }
j1() { M 35,897 w:1 469,61 "wait:Dimension Set" w:.4 "in:Dimension Set:440,327" w:.4 "in:Dimension Set:188,369" w:.6 380,61 w:.8 m:1300,700 w:.6; }
k1() { M k:alt+f w:.3 k:a "wait:Save As" "f:C:\\fw\\bathroom.bmf" k:Return w:1; }                       # left out of the film but for the last second
k2() { M k:alt+t w:.5 278,189 "wait:Material" w:.6 "in:Material List:200,124" w:1; }
k3() { M "in:Material List:584,381" w:.6 m:1300,700 w:1; }
k5() { M 98,897 w:1.5; }
J() { GLIDE= M m:$(pt $1); }                 # the last step onto a wall in one jump: the program picks the door's side at the first touch
g1() { kind 353 2; M 150,191 w:.4 m:$(pt 1500,-900) w:.4 m:$(pt 1800,900) w:1 m:$(pt 1800,900) w:.6 m:$(pt 1500,-900) k:Escape w:.3; }
g2() { M $(pt 1600,0) w:.8; local a=$(pt 1600,0) b=$(pt 1600,-120) c=$(pt 1600,-250); M drag:$a:$b:$c w:.6 k:Escape w:.3; }
g3() { sheet; M m:$(pt 2300,-1000) w:.3 m:$(pt 700,815) w:.4 m:$(pt 60,815) w:.7 $(pt 60,815) w:.4 k:Escape w:.2; kind 353 2; M 150,191 w:.4 m:$(pt 2300,-1000) w:.3 m:$(pt 1800,900) w:.7 $(pt 1800,900) w:.5 k:Escape w:.3 m:$(pt 2600,-900) w:.4; }
g4() { M $(pt 1600,0) w:.6 k:ctrl+f "wait:Rectangular Prop" w:.3 551,337 w:1.2 m:735,366 w:1; }
g5() { M 690,652 w:.5 k:Delete w:.6 247,92 w:.7 293,164 w:.4 54,306 w:.6 150,239 w:.7 m:$(pt 2100,-600) w:.3 m:$(pt 2100,-250) w:.1; J 2100,-30; M w:.6 $(pt 2100,-30) w:.6 k:Escape w:.2 m:$(pt 3200,-700); }
sheet() { M 441,92 w:.8 293,164 w:.4 k:End w:.3 k:Return w:.7 150,191 w:.5; }
e4() { sheet; M m:$(pt 1000,-1100) w:.6 m:$(pt 700,815) w:.5 m:$(pt 60,815) w:1 m:$(pt 300,700) w:.8 m:$(pt 1000,-1100) w:.4 k:Escape w:.3; }
f2() { local a=$(pt 300,1180) b=$(pt 1500,1400) c=$(pt 2110,2250); M $a w:.8 drag:$a:$b:$c w:.8 k:Escape w:.3; c=$(pt 2110,2440); local X=396; import -window root -crop 1x1+403+350 +repage -depth 8 txt:- | grep -qi FFFFFF && X=404; M $X,369 w:.7 drag:$X,369:$b:$c w:.8 k:Escape w:.3 m:$(pt 2200,-500); }
g6() { M $(pt 800,1576) w:.7 k:Delete w:.8 m:$(pt 3200,-700); }
k4() { M m:570,555 w:2.2 m:630,285 w:2.8 m:860,740 w:3; }       # places on the plan after Zoom Extents: toilet, tub, hall
