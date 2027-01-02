# auto.sh NAME [MAXSTEPS]: accepts every default while a pattern is drafted (graphic mode).
# Black screen (a drawn piece, "Do you want to Save?") -> screenshot shots/NAME-N.png and y; other screen -> Enter.
# Stops at the designer menus again ("Garment Complete"), after at least one piece, or after MAXSTEPS.
J=${JOB:-oc-try-dress-shop-2}; W=$HOME/tmp/$J; SHOP=${SHOP:?workshop folder}; export DISPLAY=:${D:-530}
$SHOP/tools/pause -r $J >/dev/null
win=$(xdotool search --name DOSBox | tail -1); xdotool windowfocus $win 2>/dev/null
n=0; i=0; : > $W/shots/$1.log
press(){ xdotool keydown $1; sleep .15; xdotool keyup $1; }
while [ $i -lt ${2:-40} ]; do
  i=$((i+1)); sleep 3; import -window $win $W/shots/auto.png
  black=$(convert $W/shots/auto.png -fill white +opaque black -format '%[fx:int(100*(1-mean))]' info:)
  if [ $black -gt 80 ]; then sleep 2; import -window $win $W/shots/auto.png
     lines=$(convert $W/shots/auto.png -crop 500x400+0+0 -fill black +opaque '#00aa00' -fill white -opaque '#00aa00' -format '%[fx:int(w*h*mean)]' info:)
     n=$((n+1)); cp $W/shots/auto.png $W/shots/$1-$n.png; echo "step $i piece $n lines=$lines" >> $W/shots/$1.log; press y; sleep 2
  else
     echo "step $i enter black=$black" >> $W/shots/$1.log; cp $W/shots/auto.png $W/shots/$1-e$i.png; press Return
  fi
  if [ $n -gt 0 ]; then import -window $win $W/shots/auto.png; p=$(convert $W/shots/auto.png -format '%[hex:p{60,100}]' info:); case $p in 00AA00*) break;; esac; fi
done
sleep 1; import -window $win $W/shots/$1-end.png
$SHOP/tools/pause $J >/dev/null
