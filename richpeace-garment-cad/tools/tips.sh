# in the box: hover each button, crop the tooltip.  tips.sh PREFIX x y [x y ...]
W=$HOME/work/richpeace-garment-cad; export DISPLAY=:112; p=$1; shift; n=0; list=
while [ $# -gt 1 ]; do
  xdotool mousemove 600 700; sleep 0.3; xdotool mousemove $1 $2; sleep 1.3
  cy=$(($2-15)); [ $cy -lt 0 ] && cy=0
  import -window root -crop 260x60+$(($1>1000?$1-200:$1-12))+$cy +repage $W/shots/$p-$n.png
  montage -label "$1,$2" $W/shots/$p-$n.png -geometry +0+0 $W/shots/$p-$n.png
  list="$list $W/shots/$p-$n.png"; n=$((n+1)); shift 2
done
montage $list -tile 4x -geometry +3+3 $W/shots/$p.png
