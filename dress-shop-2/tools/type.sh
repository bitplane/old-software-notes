# type.sh SHOT VALUE... : types each value and presses Enter; "-" only presses Enter. Fast version of k.sh for the entry screens.
J=${JOB:-oc-try-dress-shop-2}; W=$HOME/tmp/$J; SHOP=${SHOP:?workshop folder}; export DISPLAY=:${D:-530}
$SHOP/tools/pause -r $J >/dev/null
win=$(xdotool search --name DOSBox | tail -1); xdotool windowfocus $win 2>/dev/null
s=$1; shift
for v in "$@"; do [ "$v" = - ] || { xdotool type --delay 120 -- "$v"; sleep .3; }; xdotool keydown Return; sleep .12; xdotool keyup Return; sleep .35; done
sleep 1.5; import -window $win $W/shots/$s.png
$SHOP/tools/pause $J >/dev/null
