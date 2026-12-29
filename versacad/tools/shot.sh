#!/bin/bash
# shot.sh NAME DISPLAYNUM : PNG of the DOSBox-X window into $VCW/shots/NAME.png
W=${VCW:-$HOME/tmp/oc-try-versacad}; N=${2:?usage: shot.sh NAME DISPLAYNUM}
mkdir -p "$W/shots"; export DISPLAY=:$N
id=$(xdotool search --onlyvisible --class dosbox 2>/dev/null | tail -1)
[ -n "$id" ] || { echo "no dosbox window on :$N"; exit 1; }
import -window "$id" "$W/shots/$1.png" && echo "$W/shots/$1.png"
