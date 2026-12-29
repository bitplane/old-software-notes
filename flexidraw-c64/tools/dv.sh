#!/bin/bash
# drive with C64 pixel coordinates: P:X:Y touch canvas pixel, M:ROW touch menu row 0..12, mv:X:Y move; rest as drive.sh
d=$(dirname "$0")/drive.sh
ix(){ python3 -c "print(round(60+1.875*($1+0.5)),94+2*$2+1)"; }
for a in "$@"; do case $a in
  P:*) IFS=: read -r _ x y <<<"$a"; read X Y < <(ix $x $y); bash $d c:$X:$Y w:0.5;;
  mv:*) IFS=: read -r _ x y <<<"$a"; read X Y < <(ix $x $y); bash $d m:$X:$Y w:0.5;;
  D:*) IFS=: read -r _ x y x2 y2 <<<"$a"; read X Y < <(ix $x $y); read X2 Y2 < <(ix $x2 $y2); bash $d d:$X:$Y:$X2:$Y2;;
  M:*) bash $d c:615:$((101+32*${a#M:})) w:0.7;;
  *) bash $d "$a";;
esac; done
