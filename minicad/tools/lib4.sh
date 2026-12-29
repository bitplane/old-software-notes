export DISPLAY=:175; cd $HOME/work/minicad
. ./lib3.sh
grab(){ import -window root shots/$1.png; }
sm(){ n=$1; shift; montage -label %t -pointsize 22 $(for f in "$@"; do echo shots/$f.png; done) -tile 2x -geometry 640x480+3+3 shots2/$n.png; }
win(){ for w in $(xdotool search --onlyvisible --name ""); do echo "$(xdotool getwindowname $w) | $(xdotool getwindowgeometry $w | tr '\n' ' ')"; done; }
# close a dialog with its title-bar X; res: open Resources below the drawing
closedlg(){ w=$(xdotool search --onlyvisible --name "$1" | head -1); [ -n "$w" ] || return; eval $(xdotool getwindowgeometry --shell $w); c $((X+WIDTH-11)) $((Y-31)) 2; }
res(){ k ctrl+r; sleep 3; w=$(xdotool search --onlyvisible --name "^Resources" | head -1); xdotool windowmove $w 300 545; sleep 2; }
# close the newest dialog with its title-bar X; print its name
dlgx(){ local i n; w=; for i in $(xdotool search --onlyvisible --name "." 2>/dev/null); do n=$(xdotool getwindowname $i); case $n in "MiniCad DEMO"*|"Obj Info"*|Resources*|Openbox*|"") ;; *) w=$i; echo "dialog: $n";; esac; done; [ -n "$w" ] || { echo "no dialog"; return; }; eval $(xdotool getwindowgeometry --shell $w); c $((X+WIDTH-11)) $((Y-31)) 2; }
