# am.sh KEY : Right Amiga + KEY
export DISPLAY=:479; xdotool keydown Super_R; sleep .3; xdotool keydown $1; sleep .15; xdotool keyup $1; sleep .2; xdotool keyup Super_R; sleep 2
