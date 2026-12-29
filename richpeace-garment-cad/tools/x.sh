# in the box: drive display :112.   x.sh shot NAME [crop] | click X Y | key K | type TEXT | wins
W=$HOME/work/richpeace-garment-cad; export DISPLAY=:112
while [ $# -gt 0 ]; do
  case $1 in
    shot) import -window root $W/shots/$2.png; shift 2;;
    click) xdotool mousemove $2 $3; sleep 0.3; xdotool mousedown ${BTN:-1}; sleep 0.15; xdotool mouseup ${BTN:-1}; sleep 0.8; shift 3;;
    rclick) xdotool mousemove $2 $3; sleep 0.3; xdotool mousedown 3; sleep 0.15; xdotool mouseup 3; sleep 0.8; shift 3;;
    move) xdotool mousemove $2 $3; sleep 0.5; shift 3;;
    key) xdotool key --delay 100 $2; sleep 0.8; shift 2;;
    type) xdotool type --delay 80 "$2"; sleep 0.5; shift 2;;
    wait) sleep $2; shift 2;;
    wins) for i in $(xdotool search --onlyvisible --name '.+'); do echo "$i $(xdotool getwindowname $i) $(xdotool getwindowgeometry $i | tr '\n' ' ')"; done; shift;;
    *) echo "?? $1"; shift;;
  esac
done
