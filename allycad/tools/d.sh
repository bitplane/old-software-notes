# run in the box: d.sh SHOTNAME|- CMD...  drive AllyCAD on :111, then screenshot to shots/SHOTNAME.png
#  "c X Y" left click, "r X Y" right click, "k KEY..." keys, "t TEXT" type, "l TEXT" type + Enter, "s N" sleep,
#  "m CMD" type a macro command on the command line, anything else is passed to xdotool
export DISPLAY=:111; W=${ALLY_WORK:-$HOME/work/allycad}; n=$1; shift
btn() { xdotool mousemove $1 $2; sleep 0.3; xdotool mousedown $3; sleep 0.15; xdotool mouseup $3; }
for a in "$@"; do
  set -f; v=${a%% *}; rest=${a#* }
  case $v in
    c) btn $rest 1;; r) btn $rest 3;; k) xdotool key --delay 150 $rest;; t) xdotool type --delay 60 -- "$rest";;
    l) xdotool type --delay 60 -- "$rest"; sleep 0.2; xdotool key Return;; s) sleep $rest;;
    *) eval "xdotool $a";;
  esac
  set +f; sleep 0.7
done
[ "$n" = - ] || { sleep 0.8; import -window root $W/shots/$n.png; }
