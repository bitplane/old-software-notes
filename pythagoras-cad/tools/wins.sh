# wins.sh - list visible windows
. "$(dirname "$0")/env.sh"; export DISPLAY=:$DISPNO
for i in $(timeout 10 xdotool search --onlyvisible --name . 2>/dev/null); do echo "$i | $(xdotool getwindowname $i) | $(xdotool getwindowgeometry $i | tail -2 | tr '\n' ' ')"; done
