export DISPLAY=:${N:-104}
w=$(xdotool search --name 'FelixCAD' | tail -1); for i in $(xdotool search --name 'FelixCAD'); do xdotool getwindowname $i | grep -q '^FelixCAD' && w=$i; done
xdotool windowmove $w 0 0 windowsize $w 1022 735
