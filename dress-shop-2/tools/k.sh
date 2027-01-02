# k.sh SHOT ITEM...   ITEM: key:NAME  code:N (keycode)  t:TEXT  s:SECONDS . Resumes DOSBox-X, sends, screenshots to shots/SHOT.png, pauses.
J=${JOB:-oc-try-dress-shop-2}; W=$HOME/tmp/$J; SHOP=${SHOP:?workshop folder}; export DISPLAY=:${D:-530}
$SHOP/tools/pause -r $J >/dev/null
win=$(xdotool search --name DOSBox | tail -1); [ -n "$win" ] && xdotool windowfocus $win 2>/dev/null
s=$1; shift
for k in "$@"; do case $k in
 key:*|code:*) v=${k#*:}; xdotool keydown $v; sleep .15; xdotool keyup $v; sleep .6;;
 t:*) xdotool type --delay 150 -- "${k#t:}"; sleep .5;;
 s:*) sleep ${k#s:};;
 snap:*) import -window ${win:-root} $W/shots/${k#snap:}.png;;
esac; done
sleep 1.5; import -window ${win:-root} $W/shots/$s.png
$SHOP/tools/pause $J >/dev/null
