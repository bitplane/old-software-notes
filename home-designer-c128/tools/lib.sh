# source inside the box
export DISPLAY=:225
W=$HOME/work/home-designer-c128; cd $W
win() { xdotool search --name 'VICE \(C128\)' | tail -1; }
focus() { xdotool windowfocus $(win) 2>/dev/null; }
mon() { timeout 10 bash -c 'printf "%s\n" "$1" > "$2"' _ "$1" $W/kb.fifo; sleep 1; }
kb() { mon "keybuf $1"; sleep ${2:-1.5}; }          # \x0d = RETURN, lower case = unshifted
v() { kb "$1\x0d" ${2:-2}; }
warp() { mon "warp $1"; }
key() { focus; xdotool keydown $1; sleep .12; xdotool keyup $1; sleep ${2:-.4}; }
j() { focus; local k; case $1 in up) k=KP_Equal;; down) k=KP_Multiply;; left) k=KP_Subtract;; right) k=KP_Add;; fire) k=KP_Enter;; esac
  xdotool keydown $k; sleep ${2:-.1}; xdotool keyup $k; sleep .3; }
shot() { import -window $(win) shots/$1.png; }
sheet() { local out=$1; shift; montage -label %t -geometry 480x+4+4 -tile 3x $(for f in "$@"; do echo shots/$f.png; done) shots/$out.png; }
# crosshair = sprite 0; steer it to sprite coordinates SX SY by reading the VIC back
pos() { : > relay.log; printf "%s\n" "m d000 d010" > kb.fifo; local n; for n in 1 2 3 4 5 6 7 8 9 10; do sleep .1; grep -aq ">C:d010 " relay.log && break; done; local r hi
  r=($(grep -ao '>C:d000 .*' relay.log | head -1 | awk '{print $2,$3}')); hi=$(grep -ao '>C:d010  [0-9a-f]*' relay.log | head -1 | awk '{print $2}')
  PX=$((16#${r[0]} + 256*(16#$hi & 1))); PY=$((16#${r[1]})); }
tap() { focus; local k; case $1 in up) k=KP_Equal;; down) k=KP_Multiply;; left) k=KP_Subtract;; right) k=KP_Add;; esac
  xdotool keydown $k; sleep $2; xdotool keyup $k; sleep .1; }
goto() { local n d t last= stuck=0; for n in $(seq 1 24); do pos; [ "$last" = "$PX,$PY" ] && stuck=$((stuck+1)) || stuck=0; last="$PX,$PY"; [ $stuck -ge 3 ] && { echo "STUCK $PX $PY"; return 1; }
    if [ $PX != $1 ]; then d=$(($1-PX)); t=$(awk -v a=${d#-} 'BEGIN{h=a/70; if(h<.02)h=.02; if(h>.9)h=.9; print h}'); [ $d -gt 0 ] && tap right $t || tap left $t
    fi
    if [ $PY != $2 ]; then d=$(($2-PY)); t=$(awk -v a=${d#-} 'BEGIN{h=a/70; if(h<.02)h=.02; if(h>.9)h=.9; print h}'); [ $d -gt 0 ] && tap down $t || tap up $t
    fi
    [ $((PX-$1)) -ge -1 ] && [ $((PX-$1)) -le 1 ] && [ $((PY-$2)) -ge -1 ] && [ $((PY-$2)) -le 1 ] && return 0
  done; echo "goto $1 $2 stopped at $PX $PY"; }
at() { goto $1 $2; j fire .15; sleep ${3:-1}; }
# stop the emulator that start.sh started
stop() { [ -f vice.pid ] && { local p=$(cat vice.pid); local k="$p $(kids $p)"; kill -CONT $k 2>/dev/null; kill $k 2>/dev/null; }; sleep 3; }
# fresh start and on into the editor:  boot [program-disk] [data-disk]
boot() { stop; bash scripts/start.sh "$@"; sleep 8; warp on; sleep 18; warp off; sleep 2; kb '2\x0d' 2; warp on; sleep 22; warp off; sleep 3; mon 'bank io'; }
# digitize at screen pixel X Y of the 320x200 picture
pt() { goto $(($1+12)) $(($2+40)); j fire .15; sleep ${3:-1.2}; }
ret() { kb '\x0d' ${1:-2}; }
# screenshot sheet: sheet name...
sm() { (cd shots; montage -label %t -geometry 420x370+2+2 -tile 4x $(for f in "$@"; do echo $f.png; done) m.png); }
# pause / continue everything under the sandbox that start.sh made
kids() { local p; for p in $(ps -o pid= --ppid $1); do echo $p; kids $p; done; }
pause() { kill -STOP $(kids $(cat vice.pid)) 2>/dev/null; }
cont() { kill -CONT $(kids $(cat vice.pid)) 2>/dev/null; sleep .5; }
list() { mon 'detach 9' >/dev/null; sleep 2; c1541 $1 -list 2>/dev/null | grep -v -e OPEN -e D64 -e Unit; mon "attach \"$W/$1\" 9"; }
move() { goto $(($1+12)) $(($2+40)); }
esc() { kb '\x1b' 1; ret 2; }
redraw() { v 'rep' 7; }
# one command, a picture, ESC:  try NAME 'command'
try() { v "$2" 3; shot $1; kb '\x1b' .6; ret 1.5; }
