# run in the box after each start: close the help window that opens with the program, put the main window at 0,0
export DISPLAY=:119
xdotool mousemove 753 19 click 1; sleep 1
wid=$(xdotool search --name '^FAST PLANS' | head -1); xdotool windowsize $wid 1024 740 windowmove $wid 0 0; sleep 1
