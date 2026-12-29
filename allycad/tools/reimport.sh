# run in the box: reimport.sh FILE.DWG|FILE.DXF...  - like reopen.sh, going through the DWG Import wizard (Next, Finish)
W=$HOME/work/allycad; D="bash $W/scripts/d.sh"
for f in "$@"; do
  $D - "c 72 102" "s 1" "t C:\\drawings\\$f" "k Return" "s 3" "c 570 548" "s 2" "c 570 548" "s 4" "c 180 73" 'l #zoom "A"' "s 1"
  DISPLAY=:111 import -window root -crop 856x580+104+140 $W/shots/re_$f.png
done
