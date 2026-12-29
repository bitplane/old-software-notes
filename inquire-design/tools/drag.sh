# drag.sh X1 Y1 X2 Y2 : slow drag, button held, small steps
export DISPLAY=:121
xdotool mousemove $1 $2; sleep .5; xdotool mousedown 1; sleep .4
for i in $(seq 1 20); do xdotool mousemove $(( $1+($3-$1)*i/20 )) $(( $2+($4-$2)*i/20 )); sleep .12; done
sleep .4; xdotool mouseup 1; sleep 1
