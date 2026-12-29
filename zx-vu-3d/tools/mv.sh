# mv.sh KEY N [PERIOD] : move N steps in slow mode (hold Caps Shift + KEY, one step per PERIOD s)
export DISPLAY=:${D:-156}
t=$(python3 -c "print($2*${3:-0.2})")
xdotool keydown Shift_L; sleep 0.05; xdotool keydown $1; sleep $t; xdotool keyup $1; sleep 0.03; xdotool keyup Shift_L; sleep 0.3
