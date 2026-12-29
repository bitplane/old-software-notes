#!/bin/bash
# d.sh cmd...: cmds "c X Y" click, "m X Y", "k KEY", "t TEXT", "s NAME" shot, "w SECS", "b N"
export DISPLAY=:${N:-128}
W=${WORK:-$HOME/work/arcade-atari}
D="python3 $W/scripts/drive.py $W :${N:-128} --desktop"
for a in "$@"; do set -- $a
  case $1 in
    c) $D click $2 $3 ${4:-1}; sleep 0.4;;
    m) $D move $2 $3; sleep 0.4;;
    k) xdotool key --delay 80 "${@:2}"; sleep 0.3;;
    t) xdotool type --delay 90 -- "${a#t }"; sleep 0.3;;
    b) $D button $2; sleep 0.4;;
    s) import -window root $W/shots/$2.png;;
    w) sleep $2;;
  esac
done
