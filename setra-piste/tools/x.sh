# drive: x.sh shot NAME [WxH] | key K.. | click X Y [btn] | type TEXT | cmd "PISTE COMMAND".. | wins
. "$(dirname "$0")/env.sh"; export DISPLAY=:$D
c=$1; shift
case $c in
 shot) import -window root "$W/shots/$1.png"; [ -n "${2-}" ] && convert "$W/shots/$1.png" -resize "$2" "$W/shots/$1.png"; true;;
 key) for k in "$@"; do xdotool key "$k"; sleep 0.4; done;;
 click) xdotool mousemove $1 $2 sleep 0.2 click ${3-1};;
 type) xdotool type --delay 60 "$1";;
 cmd) for l in "$@"; do xdotool type --delay 40 "$l"; xdotool key Return; sleep 1; done;;
 wins) for i in $(xdotool search --onlyvisible --name ''); do echo "$i $(xdotool getwindowname $i) $(xdotool getwindowgeometry $i | tr '\n' ' ')"; done;;
esac
