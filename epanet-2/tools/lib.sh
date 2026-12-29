# helpers for driving the program on :135 (source inside tools/box)
export DISPLAY=:135; SHOTS=$HOME/tmp/oc-try-epanet-2/shots
c(){ xdotool mousemove $1 $2; sleep .25; xdotool click ${3:-1}; sleep .5; }   # click x y [button]
dc(){ xdotool mousemove $1 $2; sleep .25; xdotool click --repeat 2 --delay 90 1; sleep .8; }
k(){ for x in "$@"; do xdotool key $x; sleep .35; done; }
t(){ xdotool type --delay 40 "$1"; sleep .4; }
s(){ sleep ${2:-1}; import -window root $SHOTS/$1.png; }
sheet(){ n=$1; shift; (cd $SHOTS; montage -label %t "$@" -tile 2x -geometry +3+3 $n.png); }
