#!/bin/bash
# drive.sh CMD...  (run inside tools/box; D=display, W=work folder). One command per argument:
#  k:KEY[*N]  tap a host key N times (xdotool name)   s+KEY  SHIFT   c+KEY  C= (host Tab)   t+KEY  CTRL (host Control_L)
#   write them as k:s+l, k:c+s, k:t+9
#  t:TEXT     type text (lower case letters, digits, space . - + : * /)
#  j:DIR:SEC  hold joystick in port 2 (up down left right fire up+left...)
#  go:X,Y     move the cursor from HOME by cursor keys, in pixels, with step sets 1 (C=+F1, 1px) and 2 (C=+F3, 8px)
#  w:SEC wait    warp  toggle warp    s:NAME  screenshot to shots/NAME.png (the VICE window without frame, 720x544)
# C64 keys: cursor = Right/Left/Down/Up, HOME = Home, DEL = BackSpace, RUN/STOP = Escape, F1..F8, ↑ = asciicircum,
# ← = underscore, * = asterisk, RETURN = Return (= fire button in Hi-Eddi).
export DISPLAY=:${D:-135}; W=${W:-$HOME/work/hi-eddi-plus}
win=$(xdotool search --name 'VICE \(C64SC\)' | tail -1); [ -n "$win" ] || { echo 'no VICE window' >&2; exit 1; }; xdotool windowactivate --sync $win 2>/dev/null; xdotool windowfocus $win
HOLD=${HOLD:-0.1}; GAP=${GAP:-0.22}; tap(){ xdotool keydown "$1"; sleep $HOLD; xdotool keyup "$1"; sleep $GAP; }
mod(){ xdotool keydown "$1"; sleep 0.1; tap "$2"; xdotool keyup "$1"; sleep 0.2; }
jk(){ case $1 in up) echo KP_Divide;; down) echo KP_Multiply;; left) echo KP_Subtract;; right) echo KP_Add;; fire) echo KP_Enter;; esac; }
key(){ case $1 in s+*) mod Shift_L "${1#s+}";; c+*) mod Tab "${1#c+}";; t+*) mod Control_L "${1#t+}";; *) tap "$1";; esac; }
rep(){ local i; for ((i=0;i<$2;i++)); do key "$1"; done; }
for a in "$@"; do case $a in
  k:*) s=${a#k:}; n=1; [[ $s == ?*\*[0-9]* ]] && { n=${s##*\*}; s=${s%\**}; }; rep "$s" $n;;
  t:*) s=${a#t:}; for ((i=0;i<${#s};i++)); do c=${s:i:1}; case $c in ' ') c=space;; .) c=period;; -) c=minus;; +) c=plus;; :) c=colon;; /) c=slash;; '*') c=asterisk;; ',') c=comma;; =) c=equal;; esac; tap $c; done;;
  go:*) IFS=, read -r x y <<<"${a#go:}"; key Home; key c+F3; rep Right $((x/8)); rep Down $((y/8)); key c+F1; rep Right $((x%8)); rep Down $((y%8));;
  j:*) IFS=: read -r _ dir sec <<<"$a"; ks=(); for d in ${dir//+/ }; do ks+=($(jk $d)); done
       for x in "${ks[@]}"; do xdotool keydown $x; done; sleep ${sec:-0.1}; for x in "${ks[@]}"; do xdotool keyup $x; done; sleep 0.2;;
  w:*) sleep ${a#w:};;
  warp) xdotool keydown Alt_L key w keyup Alt_L; sleep 0.3;;
  s:*) mkdir -p $W/shots; import -window $win -crop 720x544+0+0 +repage $W/shots/${a#s:}.png;;
  full:*) import -window root $W/shots/${a#full:}.png;;
esac; done
