# reopen2.sh FILE...: open each drawing, zoom to its objects, crop canvas to shots/re_FILE.png
W=$HOME/work/allycad; D="bash $W/scripts/d.sh"
for f in "$@"; do
  $D - "c 72 102" "s 2" "t C:\\drawings\\$f" "k Return" "s 3" "c 180 73" "k ctrl+a" 'l #redraw' "s 1" 'l #zoom "W"' "s 1" "c 482 385" "c 582 465" "s 2"
  DISPLAY=:111 import -window root -crop 856x580+104+140 $W/shots/re_$f.png
done
