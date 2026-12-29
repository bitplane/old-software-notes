# hover.sh - hover every tool icon and toolbar button, crop the tooltip, stack them into shots/tips.png
. "$(dirname "$0")/env.sh"; export DISPLAY=:$DISPNO; cd $W; mkdir -p tips
n=0
tip(){ n=$((n+1)); xdotool mousemove 500 500; sleep .5; xdotool mousemove $1 $2; sleep 2; xdotool mousemove $(($1+1)) $2; sleep .7
  import -window root png:- | convert png:- -crop 260x34+$1+$(($2+22)) +repage -background white -gravity west -splice 45x0 -fill red -pointsize 14 -annotate +2+0 "$n" tips/$(printf %02d $n).png; }
for y in 328 352 376 401 426 450 475 499; do for x in 15 38 60 83; do tip $x $y; done; done
for x in 111 135 160 186 210 240 265 295 321 345 370 397 421; do tip $x 53; done
montage tips/*.png -tile 3x -geometry +4+4 shots/tips.png
