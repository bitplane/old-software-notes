# reopen3.sh NAME...: open NAME.DRG, then load NAME.GEO
W=$HOME/work/allycad; D="bash $W/scripts/d.sh"
for f in "$@"; do
  $D - "c 72 102" "s 2" "t C:\\drawings\\$f.DRG" "k Return" "s 3" "c 180 73" "k ctrl+a" 'l #redraw' "s 1" "l LOADGEOM \"C:\\drawings\\$f.GEO\"" "s 3"
  DISPLAY=:111 import -window root -crop 856x580+104+140 $W/shots/re_$f.png
done
