# in the box: d.sh SHOTNAME|- CMD...  drive AllyCAD on :1361, then screenshot to shots/SHOTNAME.png
#  "c X Y" left click, "r X Y" right click, "k KEY..." keys, "t TEXT" type, "l TEXT" type + Enter, "s N" sleep
export DISPLAY=:1361; W=~/work/allycad; n=$1; shift
btn() { xdotool mousemove $1 $2; sleep 0.2; xdotool mousedown $3; sleep 0.1; xdotool mouseup $3; }
for a in "$@"; do
  set -f; v=${a%% *}; rest=${a#* }
  case $v in
    c) btn $rest 1;; r) btn $rest 3;; k) xdotool key --delay 120 $rest;; t) xdotool type --delay 30 -- "$rest";;
    l) xdotool type --delay 30 -- "$rest"; sleep 0.2; xdotool key Return;; s) sleep $rest;;
    *) eval "xdotool $a";;
  esac
  set +f; sleep 0.4
done
[ "$n" = - ] || { sleep 0.5; import -window root $W/shots/$n.png; }
