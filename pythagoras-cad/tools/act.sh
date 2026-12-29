# act.sh SHOT STEP... - STEP is "click X Y [button]", "drag X1 Y1 X2 Y2", "move X Y", "dbl X Y", "key NAME..", "type TEXT", "sleep N" or "shot NAME";
# a screenshot goes to shots/SHOT.png at the end ("-" for none). Run: tools/box timeout 120 bash .../act.sh ...
. "$(dirname "$0")/env.sh"; export DISPLAY=:$DISPNO; cd $W
s=$1; shift
P=${PAUSE:-1.2}
# Wine leaves a screen-sized InputOnly "clip" window after a dialog, which swallows every later click: unmap it
unclip(){ for w in $(xwininfo -root -children | awk '/\(has no name\): \(\)  1024x768\+0\+0/{print $1}'); do xdotool windowunmap $w 2>/dev/null; done; }
for a in "$@"; do v=${a%% *}; r=${a#* }; case $v in
  sleep) sleep $r;;
  shot) import -window root shots/$r.png;;
  click|dbl) unclip; set -- $r; xdotool mousemove $1 $2; sleep .4; n=1; [ $v = dbl ] && n=2
         for i in $(seq $n); do xdotool mousedown ${3:-1}; sleep .15; xdotool mouseup ${3:-1}; sleep .1; done; sleep $P;;
  move) xdotool mousemove $r; sleep $P;;
  drag) unclip; set -- $r; xdotool mousemove $1 $2; sleep .4; xdotool mousedown ${5:-1}; sleep .4; xdotool mousemove $((($1+$3)/2)) $((($2+$4)/2)); sleep .4; xdotool mousemove $3 $4; sleep .6; xdotool mouseup ${5:-1}; sleep $P;;
  key) xdotool key --delay 150 $r; sleep $P;;
  type) xdotool type --delay 90 -- "$r"; sleep $P;;
  *) echo "bad step $a";;
esac; done
[ "$s" = - ] || import -window root shots/$s.png
