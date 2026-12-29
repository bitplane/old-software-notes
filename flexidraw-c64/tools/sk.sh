export DISPLAY=:148; win=$(xdotool search --name 'VICE \(C64SC\)' | tail -1); xdotool windowfocus $win
xdotool keydown Shift_L; sleep .15; xdotool keydown $1; sleep .15; xdotool keyup $1; xdotool keyup Shift_L; sleep .4
