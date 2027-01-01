export DISPLAY=:448; W=~/work/cad-gem-c64; cd $W
P=$(cat $W/vice.pid); kill -CONT $P; trap 'kill -STOP $P 2>/dev/null' EXIT
win=$(xdotool search --name 'VICE \(C64SC\)' | head -1); xdotool windowfocus --sync $win 2>/dev/null
mon() { timeout 10 bash -c 'printf "%s\n" "$1" > "$2"' _ "$1" $W/kb.fifo; sleep ${2:-.35}; }
snapname() { echo "$W/shots/$1.png"; }
# picture of the C64 screen made by the emulator (384x272)
shot() { local f=$W/shots/$1.png n; rm -f "$f"; mon "screenshot \"$f\" 2" .2; for n in $(seq 30); do [ -s "$f" ] && break; sleep .1; done; }
h() { import -window $win -crop 384x250+30+40 rgb:- | md5sum; }
# wait until the screen has stayed the same for N quarter seconds
settle() { local need=${1:-4} a b s=0 n=0; a=$(h); while [ $n -lt 200 ]; do sleep .25; b=$(h); if [ "$a" = "$b" ]; then s=$((s+1)); [ $s -ge $need ] && return 0; else s=0; a=$b; fi; n=$((n+1)); done; echo "never settled"; }
# wait for the screen to change from hash $1, then settle
changed() { local n=0; while [ "$(h)" = "$1" ] && [ $n -lt ${2:-40} ]; do sleep .2; n=$((n+1)); done; [ $n -lt ${2:-40} ] || echo "no change ${3:-}"; settle 3; }
kb() { local a=$(h); mon "keybuf $1" .1; changed "$a" 40 "after $1"; }
v() { kb "$1\x0d"; }
ret() { kb '\x0d'; }
plus() { kb '+'; }
warp() { mon "warp $1"; }
attach() { mon "attach \"$1\" 8" 1; }
k() { xdotool keydown $1; sleep ${2:-.15}; xdotool keyup $1; sleep .3; }
esc() { local a d; for d in .15 .2 .3 .45; do a=$(h); xdotool keydown Escape; sleep $d; xdotool keyup Escape; sleep .8; [ "$(h)" != "$a" ] && break; done; [ "$(h)" = "$a" ] && echo "esc: no change"; settle 6; }
j() { local k; case $1 in up) k=KP_Divide;; down) k=KP_Multiply;; left) k=KP_Subtract;; right) k=KP_Add;; esac; xdotool keydown $k; sleep $2; xdotool keyup $k; sleep .15; }
fire() { xdotool keydown KP_Enter; sleep .3; xdotool keyup KP_Enter; sleep .4; }
pos() { local r hi n t; for n in 1 2 3; do : > $W/relay.log; mon 'm d000 d010' .1
    for t in 1 2 3 4 5 6 7 8 9 10; do grep -aq '>C:d010 ' $W/relay.log && break; sleep .2; done
    r=($(grep -ao '>C:d000 .*' $W/relay.log | head -1 | awk '{print $2,$3}')); hi=$(grep -ao '>C:d010  [0-9a-f]*' $W/relay.log | head -1 | awk '{print $2}')
    [ -n "${r[1]:-}" ] && break; done
  [ -n "${r[1]:-}" ] || { echo "no sprite position"; return 1; }; PX=$((16#${r[0]} + 256*(16#${hi:-0} & 1))); PY=$((16#${r[1]})); }
MCREATE=48; MEDIT=108; MVIEW=172; MDISK=240; MRESTART=300; DLOAD=55; DSAVE=113; DSCRATCH=180; DFILES=308
undump() { local a; mon "undump \"$W/snap/$1.vsf\"" 1.5; settle 3; }
# a freshly started VICE and CAD GEM, at the main menu
fresh() { kill -CONT $P 2>/dev/null; kill $P 2>/dev/null; sleep 2; rm -f $W/kb.fifo
  bash $W/scripts/start.sh; P=$(cat $W/vice.pid); local n=0; while [ $n -lt 40 ]; do sleep .5; win=$(xdotool search --name 'VICE \(C64SC\)' 2>/dev/null | head -1); [ -n "$win" ] && [ -p $W/kb.fifo ] && break; n=$((n+1)); done
  sleep 1; xdotool windowfocus --sync $win 2>/dev/null; warp on; n=0; while [ $n -lt 90 ]; do sleep 1; [ "$(h)" = "$(cat $W/main.hash)" ] && break; n=$((n+1)); done; [ $n -lt 90 ] || echo "BOOT FAILED"; warp off; sleep 1; settle; }
pt() { v $1; v $2; v $3; }
# join mode: r = RETURN, p = next point, m = previous point
join_() { local x; for x in "$@"; do case $x in r) ret;; p) plus;; m) kb '-';; esac; done; }
newfig() { mmenu $MCREATE; warp on; v "$1"; v y; settle 8; }
tomain() { warp off; esc; }
# from the main menu: DISK > SAVE to our disk $1 under name $2 ($3 = y|n answers "save as one figure?")
save() { warp off; rm -f $W/disks/$1.d64; c1541 -format "testdata,01" d64 $W/disks/$1.d64 >/dev/null
  mmenu $MDISK; sure $DSAVE; shot dsave_$1; warp on; settle 6; [ -n "${3:-}" ] && { shot ask_$1; v $3; settle 6; }
  attach $W/disks/$1.d64; v "$2"; sleep 1; settle 8; shot saved_$1; attach $W/cadgem.d64; warp off; }
# fresh program, DISK > LOAD the only file on disks/$1.d64, then VIEW; picture $2 (default $1); the list is shots/list_$1
reopen() { fresh; menu $MDISK; menu $DLOAD; attach $W/disks/$1.d64; fire; sleep 1; warp on; settle 8; shot list_$1; warp off; goto 40 62; local a=$(h); fire; warp on; changed "$a" 50 load; settle 8; warp off; attach $W/cadgem.d64; menu $MVIEW; warp on; settle 8; warp off; shot ${2:-open_$1}; }
square() { newfig ${1:-sq}; pt -50 -30 0; pt 50 -30 0; pt 50 30 0; pt -50 30 0; tomain; join_ r p r r p r r p r r p r; tomain; }
# from the EDIT menu: LIST points (182) and lines (252) to the printer (print.txt); back in the EDIT menu after
prlist() { local x; for x in 182 252; do item 182; item $x 70; item 252 86; warp on; settle 8; warp off; done; }
# main menu VIEW, wait for the drawing, button -> ROTATE SHIFT SCALE DISTORT MOVE
view() { menu $MVIEW; warp on; settle 8; warp off; settle; }
vmenu() { local a=$(h); fire; changed "$a" 30 vmenu; settle 4; }
# in the VIEW menu: $1 = menu x, $2 = "x y" of the word below it (may be empty), then type the values
vop() { item $1 50; [ -n "$2" ] && item $2; shift 2; local x; for x in "$@"; do v $x; done; warp on; settle 10; warp off; settle; }
is_main() { shot _now; python3 -B -I $W/scripts/ismain.py $W/shots/_now.png $W/main.ref.png; }
leave() { local n; for n in 1 2 3; do goto 190 236; j down .5; fire; sleep .8; settle; is_main && return 0; done; echo "DID NOT LEAVE VIEW"; }
# the arrow is sprite 0 and the program reads its place from the VIC: write it there, no joystick needed
goto() { mon "> d010 $(printf %02x $((($1>>8)&1)))" .1; mon "> d000 $(printf '%02x %02x' $(($1&255)) ${2:-58})" .2; j left .03; j right .03; sleep .2; }
menu() { goto $1 50; local a=$(h); fire; changed "$a" 25 "menu $1"; settle 5; }
item() { goto $1 ${2:-50}; local a=$(h); fire; changed "$a" 25 "item $1"; settle 5; }
leave() { local n; for n in 1 2 3; do goto 190 236; j down .5; fire; sleep .8; settle; is_main && return 0; done; echo "DID NOT LEAVE VIEW"; }
# main-menu word, tried again while the main menu is still there; then a word below, tried again while nothing changes
mmenu() { local n a; for n in 1 2 3 4; do settle 4; goto $1 50; a=$(h); fire; changed "$a" 25 "menu $1"; settle 5; [ "$(h)" != "$a" ] && return 0; echo "retry menu $1"; sleep 1; done; }
sure() { local n a; for n in 1 2 3; do a=$(h); item $1 ${2:-50}; [ "$(h)" != "$a" ] && return 0; echo "retry item $1"; sleep 1; done; }
# print one list ($1 = 182 points, 252 lines), again until it is in print.txt; wait until the file stops growing
prone() { local t a b n m; [ $1 = 182 ] && m='POINT ' || m='FROM PT'
  for t in 1 2 3; do item 182; item $1 70; item 252 86; warp on; a=0; b=-1; n=0
    while [ $n -lt 40 ]; do sleep .7; b=$a; a=$(stat -c %s $W/print.txt 2>/dev/null || echo 0); [ $a = $b ] && grep -aq "$m" $W/print.txt && break; n=$((n+1)); [ $n -gt 12 ] && ! grep -aq "$m" $W/print.txt && break; done
    warp off; settle 4; grep -aq "$m" $W/print.txt && return 0; echo "retry list $1"; done; }
prlist() { prone 182; prone 252; }
