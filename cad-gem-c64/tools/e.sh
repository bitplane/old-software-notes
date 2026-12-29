# source inside the box
export DISPLAY=:153; W=$HOME/work/cad-gem-c64
win() { xdotool search --name 'VICE \(C64SC\)' | head -1; }
focus() { xdotool windowfocus --sync $(win) 2>/dev/null; }
k() { for key in "$@"; do xdotool keydown $key; sleep .14; xdotool keyup $key; sleep .2; done; }
type_() { local s=$1 i c; for ((i=0;i<${#s};i++)); do c=${s:i:1}; case $c in ' ') c=space;; .) c=period;; ,) c=comma;; -) c=minus;; :) c=colon;; esac; k $c; done; }
shot() { import -window $(win) -crop 720x544+0+0 $W/shots/$1.png; }
j() { local k; case $1 in up) k=KP_Divide;; down) k=KP_Multiply;; left) k=KP_Subtract;; right) k=KP_Add;; esac; xdotool keydown $k; sleep $2; xdotool keyup $k; sleep .25; }
fire() { xdotool keydown KP_Enter; sleep .25; xdotool keyup KP_Enter; sleep .6; }
alt() { xdotool keydown Alt_L; sleep .1; k $1; xdotool keyup Alt_L; sleep 2; }
attach() { alt 8; sleep 1; xdotool type --delay 60 "$1"; sleep 1; xdotool key Return; sleep 3; focus; }
# one value at a prompt, and one point (x y z)
v() { type_ "$1"; k Return; sleep ${2:-2}; }
pt() { v $1; v $2; v $3 6; }
# main menu items
main() { j up 3; j left 4; case $1 in create) j right .1;; edit) j right 1.05;; view) j right 1.7;; disk) j right 2.55;; esac; fire; sleep 5; }
# wait until the C64 screen has not changed for 2 s (max 30 s)
settle() { local a b n=0; a=$(import -window $(win) -crop 720x544+0+0 rgb:- | md5sum); while [ $n -lt 15 ]; do sleep 2; b=$(import -window $(win) -crop 720x544+0+0 rgb:- | md5sum); [ "$a" = "$b" ] && return; a=$b; n=$((n+1)); done; }
# top text line of the screen, as one strip of a log picture
top() { import -window $(win) -crop 640x32+40+88 $W/shots/top_$1.png; }
P=0
pt() { v $1 3; v $2 3; type_ "$3"; P=$((P+1)); top $(printf %02d $P); k Return; sleep 3; settle; }
# hash of the top line; Return, then wait until that line has changed and stayed the same for 1.6 s
th() { import -window $(win) -crop 640x32+40+88 rgb:- | md5sum; }
ret() { local a b c n=0; a=$(th); k Return; while [ $n -lt 25 ]; do sleep .8; b=$(th); sleep .8; c=$(th); [ "$b" = "$c" ] && [ "$b" != "$a" ] && break; n=$((n+1)); done; sleep .6; }
v() { type_ "$1"; ret; }
pt() { v $1; v $2; type_ "$3"; P=$((P+1)); top $(printf %02d $P); ret; }
# type a value, Return, keep a picture of the top line (for probing limits)
pr() { v "$1"; top $2; }
# from the main menu: DISK > SAVE, attach our disk at the name prompt, save as $1, swap the program disk back
save_() { main disk; j left 4; j right .95; fire; sleep 7; shot save1; attach $W/draw.d64; type_ $1; k Return; sleep 4; settle; settle; shot save2; attach $W/cadgem.d64; }
# in the DISK menu: item load|save|scratch|files
item() { j left 4; case $1 in load) j right .2;; save) j right .95;; scratch) j right 1.6;; files) j right 2.9;; esac; shot item; fire; sleep 6; }
# join mode: press keys, waiting for the screen after each
a() { for x in "$@"; do k $x; sleep 1; settle; done; }
# at "SAVE UNDER WHAT NAME:": attach our disk, name, wait, attach the program disk again
name_() { attach $W/draw.d64; type_ $1; k Return; sleep 6; settle; shot saved_$1; attach $W/cadgem.d64; }
# EDIT menu: ed points|lines|list|add|delete
ed() { j up 3; j left 4; case $1 in points) j right .25;; lines) j right .8;; list) j right 1.35;; add) j right 1.95;; delete) j right 2.55;; esac; shot ed; fire; sleep 5; settle; }
restart_() { [ -f $W/vice.pid ] && kill $(cat $W/vice.pid) 2>/dev/null; sleep 2; bash $W/scripts/start.sh; sleep 45; focus; }
# VIEW result screen: fire shows the VIEW menu; fire on the empty screen there returns to the main menu
back() { fire; sleep 3; settle; j down 1.2; fire; sleep 3; settle; }
# DISK > LOAD the n-th... first file of our disk (top left of the list)
loadfirst() { main disk; item load; attach $W/draw.d64; fire; sleep 8; settle; j down .15; fire; sleep 10; settle; attach $W/cadgem.d64; }
# attach that waits for the dialog to open and to close
dlg() { xdotool search --onlyvisible --name 'Attach a disk image' 2>/dev/null | head -1; }
attach() { local n; [ -n "$(dlg)" ] || { alt 8; }; for n in 1 2 3 4 5 6 7 8 9 10; do [ -n "$(dlg)" ] && break; sleep 1; done; sleep 3
  xdotool windowfocus --sync $(dlg) 2>/dev/null; xdotool type --delay 120 "$1"; sleep 2; xdotool key Return
  for n in 1 2 3 4 5 6 7 8; do sleep 1; [ -z "$(dlg)" ] && break; done; [ -n "$(dlg)" ] && echo "DIALOG STILL OPEN"; sleep 1; focus; }
fresh() { kill $(cat $W/vice.pid) 2>/dev/null; sleep 3; bash $W/scripts/start.sh >/dev/null 2>&1; focus; alt w; sleep 30; alt w; sleep 8; settle; }
newfig() { main create; settle; type_ $1; k Return; sleep 3; settle; type_ y; k Return; sleep 4; settle; sleep 6; }
endpts() { k Escape; sleep 4; settle; }
dump() { mkdir -p $W/save; rm -f $W/save/$2; c1541 $W/$1 -read ".$2" $W/save/$2 >/dev/null 2>&1; echo "== $2: $(tr "\r" "|" <$W/save/$2)"; }
