#!/bin/bash
# quit.sh - leave VICE with Alt+Q (files get closed); answers the confirm dialog
export DISPLAY=:148; W=${FLEXW:-$HOME/work/flexidraw-c64}; win=$(xdotool search --name 'VICE \(C64SC\)' | tail -1); xdotool windowfocus $win
xdotool keydown Alt_L; sleep .2; xdotool keydown q; sleep .2; xdotool keyup q; xdotool keyup Alt_L; sleep 2
import -window root $W/shots/quit.png
xdotool key alt+y; sleep 2
kill -0 $(cat $W/vice.pid) 2>/dev/null && echo still running || echo stopped
