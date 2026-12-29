#!/bin/bash
# tools/box bash .../scripts/attach.sh NAME.d64   put another disk (in the work folder) in drive 8, through Alt+8
export DISPLAY=:160; W=$HOME/work/input-cad-c64
xdotool windowfocus $(xdotool search --name 'VICE \(C64SC\)' | head -1); sleep .5
xdotool keydown Alt_L; sleep .2; xdotool keydown 8; sleep .2; xdotool keyup 8 keyup Alt_L; sleep 3
import -window root -resize 50% $W/shots/attach-dlg.png
xdotool type "/"; sleep .8; p="$W/$1"; xdotool type --delay 60 "${p#/}"; sleep .7; xdotool key Return; sleep 2
import -window root -resize 50% $W/shots/attach-done.png
