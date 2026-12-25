#!/bin/bash
# dlg.sh OUT M,I[r] ... - opens each menu item (r: then a right click for its options) and pictures the dialog, closing it with Escape
. ~/tmp/mtcad-learn/tools/nag.sh; cd ~/tmp/mtcad-learn; o=$1; shift; l=(); for a in "$@"; do k=${a%r}; bash tools/m M:$k; [ $k != $a ] && bash tools/m r:550,400; sleep .5; nag && { bash tools/m M:$k; [ $k != $a ] && bash tools/m r:550,400; sleep .5; }
 n=dg-${k/,/-}; import -display :481 -window root -crop 1000x610+97+125 +repage -trim +repage shots/$n.png; DISPLAY=:481 xdotool key Escape; sleep .3; DISPLAY=:481 xdotool key Escape; sleep .2; l+=("(" shots/$n.png -bordercolor yellow -border 1 ")"); done
montage "${l[@]}" -tile ${T:-3x} -geometry 100%+2+2 -background gray PNG8:shots/$o.png
