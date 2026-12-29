export DISPLAY=:104
w=$(xdotool search --name '^Command History' | head -1); xdotool windowmove $w 600 98 windowsize $w 412 ${1:-590}
