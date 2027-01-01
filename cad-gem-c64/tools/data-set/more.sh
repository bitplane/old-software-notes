case $N in
resaved) loadfig box;;
rot-right) vbox 48 60 78 45;;
rot-down) vbox 48 56 70 30;;
rot-clk) vbox 48 124 78 90;;
shift-right) vbox 116 188 70 10;;
shift-down) vbox 116 108 78 10;;
shift-farther) vbox 116 242 78 20;;
scale-2) vbox 179 - - 2;;
scale-half) vbox 179 - - .5;;
scale-third) vbox 179 - - .333;;
distort-width) vbox 252 116 74 2;;
distort-height) vbox 252 184 72 2;;
distort-depth) vbox 252 244 74 2;;
edit-move) loadfig square; mmenu $MEDIT; item 51; plus; plus; ret; j right .4; j down .3; fire; settle 8; shot after_$N; esc; leave;;
edit-add-point) loadfig square; mmenu $MEDIT; item 241; item 182 70; v y; settle 8; pt 0 60 0; esc; leave;;
edit-add-line) loadfig square; mmenu $MEDIT; item 241; item 252 70; warp on; join_ r p p r; warp off; shot after_$N; esc; leave;;
edit-del-line) loadfig square; mmenu $MEDIT; item 121; kb d; kb y; settle 6; shot after_$N; esc; leave;;
edit-del-point) loadfig square; mmenu $MEDIT; item 241; item 182 70; v y; settle 8; pt 0 60 0; esc; item 51; plus; plus; plus; plus; shot pre_$N; kb d; kb y; settle 6; shot after_$N; esc; leave;;
edit-del-joined) loadfig square; mmenu $MEDIT; item 51; plus; kb d; kb y; settle 6; shot after_$N; esc; leave;;
esac
