. $HOME/work/input-cad-c64/scripts/m.sh
clrl="k:l w:2 k:l w:2 k:Escape w:3"
line="k:F1 w:2 k:1 w:1 k:Return w:2 k:2 w:1 k:Return w:2"
esc="k:Escape w:2"
bash scripts/s.sh k:l w:2 k:g w:2 k:j w:3 k:Escape w:3 $(draw) k:F1 w:2 k:Home w:2 k:End w:2 q:Right*5 q:Down*5 w:1 s:m1 q:exclam w:1 q:Right*20 w:1 q:quotedbl w:1 q:Down*10 w:1 q:numbersign w:1 q:dollar w:1 q:Right*25 q:Down*23 w:1 s:m2 q:dollar w:1 $esc \
 $esc $(draw) $line k:Return w:3 s:m20 $esc $(save 20) $clrl \
 $(draw) $line k:Down w:1 k:Return w:3 s:m21 $esc $(save 21) $clrl \
 $(draw) $line k:Up w:1 k:period w:1 k:period w:1 k:Return w:3 s:m22 $esc $(save 22) $clrl \
 $(draw) k:F1 w:2 k:1 w:1 k:Return w:2 k:4 w:1 k:Return w:2 k:comma w:1 k:comma w:1 k:Return w:3 s:m23 $esc $(save 23) $clrl \
 $(draw) k:F1 w:2 k:r w:2 k:1 w:1 k:Return w:2 k:3 w:1 k:Return w:2 k:Return w:4 s:m24 $esc $esc $(save 24) $clrl \
 $(draw) k:F1 w:2 k:k w:3 k:3 w:2 s:m25a k:Return w:2 k:Return w:4 s:m25 $esc $esc $(save 25) $clrl \
 $(draw) k:F1 w:2 k:k w:3 k:3 w:2 q:plus*4 w:2 q:e*3 w:2 s:m26a k:Return w:2 k:Return w:4 s:m26 $esc $esc $(save 26) $clrl
