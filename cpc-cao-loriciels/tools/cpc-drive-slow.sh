# source this inside the box:   D=155; . ~/tmp/oc-JOB/kit/cpc-drive.sh
export DISPLAY=:$D
cpc_win() { xdotool search --name '^Caprice32' | tail -1; }
cpc_focus() { xdotool windowactivate --sync "$(cpc_win)" 2>/dev/null; sleep .3; }
tap() { local k; for k in "$@"; do xdotool keydown "$k"; sleep .16; xdotool keyup "$k"; sleep .14; done; }   # slow: a busy machine drops short presses
# Shifted characters need Shift held around the key (US layout), else the CPC key sticks and the next one is lost.
stap() { xdotool keydown Shift_L; sleep .1; tap "$1"; xdotool keyup Shift_L; sleep .25; }
typ() { local s=$1 i c n; local plain=' '"'"'.,;-=/' pk=(space apostrophe period comma semicolon minus equal slash)
  local sh='"|!?+*():$#&<>@_%^{}~' sk=(apostrophe backslash 1 slash equal 8 9 0 semicolon 4 3 7 comma period 2 minus 5 6 bracketleft bracketright grave)
  for ((i=0;i<${#s};i++)); do c=${s:i:1}
    if [[ $c == [a-z0-9] ]]; then tap "$c"
    elif [[ $c == [A-Z] ]]; then stap "${c,,}"
    elif [[ $plain == *"$c"* ]]; then n=${plain%%"$c"*}; tap "${pk[${#n}]}"
    elif [[ $sh == *"$c"* ]]; then n=${sh%%"$c"*}; stap "${sk[${#n}]}"
    else echo "typ: no key for $c" >&2; fi; done; }
line() { typ "$1"; tap Return; sleep ${2:-1}; }          # line 'run"disc' 8
shot() { import -window "$(cpc_win)" "$1"; }             # 768x540 PNG of the CPC screen with its border
joy_on()  { tap F7; }        # keyboard joystick: arrows = directions, z = fire 1, x = fire 2 (those keys stop typing)
joy_off() { tap F7 F7; }     # F7 cycles off -> keyboard -> mouse -> off
joy() { local k; case $1 in up) k=Up;; down) k=Down;; left) k=Left;; right) k=Right;; fire) k=z;; fire2) k=x;; esac
  xdotool keydown $k; sleep ${2:-.15}; xdotool keyup $k; sleep .1; }
cpc_quit() { tap F10; sleep 1; }
