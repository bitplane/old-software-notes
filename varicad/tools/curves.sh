. ~/tmp/varicad-learn/lib.sh
E0
m c:ell w:.8 "in:Ellipse:20,117" w:.4 up "in:Ellipse:220,157" F:60,30 w:.3 "in:Ellipse:126,243" w:.8 q:80,200 q:120,200 w:.6 endk w:.4; s ell; m k:Return w:.8; s ellr; E0
m c:spl w:.8 121,914 w:.7 q:150,180 q:180,220 q:210,180 q:240,220 q:270,180 w:.3 endk k:Return w:.8 k:Return w:.6; s spl2; E0
m c:spl w:.8 121,934 w:.7 q:300,180 q:330,220 q:360,180 q:390,220 q:400,180 w:.3 endk k:Return w:.8 k:Return w:.6;  s smo2; E0
m c:axi w:.8 80,934 w:.5; s axi; m q:130,130 q:220,130 endk w:.4; s axi2; m k:Return w:.4; E0; s fin
small mo $(for i in $(seq $n); do echo x$i; done)
