export DISPLAY=:489
for i in $(seq 60); do w=$(xdotool search --name '^Drawing Board$' | head -1); [ -n "$w" ] && break; sleep 1; done; sleep 5
w=$(wmctrl -l | grep 'Drawing Board' | cut -d' ' -f1 | head -1); xdotool windowsize $w 1278 694; sleep 1; xdotool windowmove $w 1 20; sleep 2; wmctrl -lG
