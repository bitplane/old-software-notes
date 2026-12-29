# pen helpers for Pen Palette: source it
export DISPLAY=:148; win=$(xdotool search --name 'VICE \(C64SC\)' | tail -1); xdotool windowfocus $win
W=$HOME/work/flexidraw-c64
pen(){ xdotool mousemove --window $win $1 $2; sleep .8; xdotool mousedown 1; sleep ${3:-.8}; xdotool mouseup 1; sleep 1; }
stroke(){ xdotool mousemove --window $win $1 $2; sleep .8; xdotool mousedown 1; sleep .6
 for i in $(seq 1 30); do xdotool mousemove --window $win $(($1+($3-$1)*i/30)) $(($2+($4-$2)*i/30)); sleep .15; done; sleep .5; xdotool mouseup 1; sleep 1; }
shot(){ import -window $win -crop 720x544+0+0 +repage $W/shots/$1.png; }
sheet(){ o=$1; shift; (cd $W/shots && montage -label %f -geometry 480x362+3+3 -tile 3x "$@" $o); }
