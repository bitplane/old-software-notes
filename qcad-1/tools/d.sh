# drive QCad: tools/box bash d.sh 'click X Y [button]' 'dclick X Y' 'drag X1 Y1 X2 Y2' 'move X Y' 'key ctrl+s' 'type text' 'sleep S' 'shot name'
# a screenshot goes to $W/run/shot.png at the end ('shot name' also saves $W/run/name.png)
bash $(dirname "$0")/pause.sh CONT; trap "bash $(dirname "$0")/pause.sh STOP" EXIT
export DISPLAY=:${N:-428}; W=${W:-~/work/qcad-1-data}
for a in "$@"; do
  c=${a%% *}; r=${a#* }; set -f; set -- $r; set +f
  case $c in
    click) xdotool mousemove $1 $2; sleep .25; xdotool click ${3:-1}; sleep .5;;
    dclick) xdotool mousemove $1 $2; sleep .25; xdotool click --repeat 2 --delay 90 1; sleep .6;;
    drag) xdotool mousemove $1 $2; sleep .2; xdotool mousedown 1; sleep .2; xdotool mousemove $3 $4; sleep .3; xdotool mouseup 1; sleep .5;;
    type) xdotool type --delay 40 -- "$r"; sleep .3;;
    key) xdotool key --delay 80 "$@"; sleep .5;;
    move) xdotool mousemove $1 $2; sleep .4;;
    sleep) sleep $1;;
    dlg) eval "$(xdotool getactivewindow getwindowgeometry --shell)"; xdotool mousemove $((X-1+$1)) $((Y-21+$2)) click 1; sleep .5;;   # click relative to the active window
    geo) xdotool getactivewindow getwindowgeometry;;
    tool) for i in 1 2 3 4; do xdotool mousemove 600 600 click 3; sleep .15; done; xdotool mousemove $1 $2 click 1; sleep .3; xdotool mousemove $3 $4 click 1; sleep .3; xdotool mousemove 49 220 click 1; sleep .4;;   # group button, tool button, then X/Y input on
    back) for i in 1 2 3 4; do xdotool mousemove 600 600 click 3; sleep .15; done;;
    pt) xdotool mousemove 178 ${3:-87} click 1; sleep .2; xdotool key End shift+Home; xdotool type --delay 40 -- "$1"; xdotool key Tab; sleep .15; xdotool key End shift+Home; xdotool type --delay 40 -- "$2"; sleep .2; xdotool mousemove 600 600 click 1; sleep .5;;   # exact point; needs the X/Y snap button on
    new) xdotool key ctrl+n; sleep 1;;
    save) xdotool key ctrl+s; sleep .8; xdotool type --delay 40 -- "$1"; sleep .2; xdotool key Return; sleep 1; xdotool getactivewindow getwindowname >>$W/run/titles.log;;
    close) xdotool key ctrl+w; sleep .8;;
    pick) xdotool mousemove $1 63; sleep .2; xdotool click 1; sleep 1; for ((k=0;k<16;k++)); do xdotool key --delay 80 Up; done; for ((k=0;k<$2;k++)); do xdotool key --delay 80 Down; done; sleep .2; xdotool key --delay 80 Return; sleep .8;;
    line) for i in 1 2 3 4; do xdotool mousemove 600 600 click 3; sleep .15; done; xdotool mousemove 49 93 click 1; sleep .3; xdotool mousemove 17 93 click 1; sleep .3; xdotool mousemove 49 220 click 1; sleep .4; while [ $# -ge 2 ]; do xdotool mousemove 178 87 click 1; sleep .2; xdotool key End shift+Home; xdotool type --delay 30 -- "$1"; xdotool key Tab; sleep .1; xdotool key End shift+Home; xdotool type --delay 30 -- "$2"; sleep .2; xdotool mousemove 600 600 click 1; sleep .4; shift 2; done; for i in 1 2 3 4; do xdotool mousemove 600 600 click 3; sleep .15; done;;
    layer) xdotool mousemove 922 110 click 1; sleep 1; xdotool type --delay 40 -- "$r"; sleep .3; xdotool mousemove 427 443 click 1; sleep .8;;
    fld) xdotool mousemove 196 $1 click 1; sleep .2; xdotool key --delay 60 End shift+Home; xdotool type --delay 40 -- "$2"; sleep .3;;
    place) xdotool mousemove 49 220 click 1; sleep .5; xdotool mousemove 178 ${3:-87} click 1; sleep .2; xdotool key End shift+Home; xdotool type --delay 40 -- "$1"; xdotool key Tab; sleep .15; xdotool key End shift+Home; xdotool type --delay 40 -- "$2"; sleep .2; xdotool mousemove 600 600 click 1; sleep .8; for i in 1 2 3 4; do xdotool mousemove 600 600 click 3; sleep .15; done;;
    txt) xdotool type --delay 60 -- "$r"; sleep .4;;
    back) for i in 1 2 3 4; do xdotool mousemove 600 600 click 3; sleep .15; done;;
    dfix) xdotool getactivewindow windowmove 10 10; sleep .5;;
    fc) xdotool mousemove $1 $2 click 1; sleep .2; xdotool key --delay 60 End shift+Home Delete; shift 2; [ -n "$*" ] && xdotool type --delay 40 -- "$*"; sleep .3;;
    shot) import -window root $W/run/$1.png;;
  esac
done
import -window root $W/run/shot.png
