#!/bin/bash
# tools/box timeout 60 bash fit.sh : after the welcome box, size the small main window to the screen (do not maximise it)
export DISPLAY=:${DPY:-178}
id=$(xdotool search --onlyvisible --name '^ArchiCAD' | head -1)
xdotool windowsize $id 1022 740; xdotool windowmove $id 0 0; sleep 2; xdotool getwindowgeometry $id
