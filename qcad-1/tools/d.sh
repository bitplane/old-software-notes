# drive QCad: tools/box bash d.sh 'click X Y [button]' 'dclick X Y' 'drag X1 Y1 X2 Y2' 'move X Y' 'key ctrl+s' 'type text' 'sleep S' 'shot name'
# a screenshot goes to $W/run/shot.png at the end ('shot name' also saves $W/run/name.png)
export DISPLAY=:${N:-137}; W=${W:-$HOME/work/qcad-1}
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
    shot) import -window root $W/run/$1.png;;
  esac
done
import -window root $W/run/shot.png
