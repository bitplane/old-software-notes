. "$(dirname "$0")/env.sh"; export DISPLAY=:$D
w=$(xdotool search --onlyvisible --name VariCAD | head -1); xdotool windowminimize $w; sleep 1; xdotool windowmap $w; xdotool windowactivate $w; sleep 2
