# nag.sh - presses "try" (試用) in the shareware notice when it shows
nag() { local w; w=$(DISPLAY=:481 xdotool search --onlyvisible --name 'MTcadご利用' 2>/dev/null | head -1); [ "$w" ] || return 1; eval $(DISPLAY=:481 xdotool getwindowgeometry --shell $w); DISPLAY=:481 xdotool mousemove $((X+213)) $((Y+170)) click 1; echo "nag $(date +%T)" >> ~/tmp/mtcad-learn/nag.log; sleep .4; }
