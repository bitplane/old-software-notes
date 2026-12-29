#!/bin/bash
# inside tools/box: shot.sh NAME  -> shots/NAME.png, lists windows
. "$(dirname "$0")/env.sh"
import -window root $J/shots/$1.png
for w in $(xdotool search --onlyvisible --name . 2>/dev/null); do echo "$w $(xdotool getwindowname $w) $(xdotool getwindowgeometry $w | tail -2 | tr -d '\n' | tr -s ' ')"; done
