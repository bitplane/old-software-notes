# usage: do.sh NAME  -- resumes the program, runs sh/NAME.act, shoots shots2/NAME.png, pauses it
W=~/work/autosketch-data; export DISPLAY=:411
tree(){ local p; echo $1; for p in $(pgrep -P $1); do tree $p; done; }
PIDS=$(tree $(cat $W/app.pid)); kill -CONT $PIDS 2>/dev/null
pause(){ kill -STOP $(tree $(cat $W/app.pid)) 2>/dev/null; }
trap pause EXIT
trap 'exit 1' TERM INT
c(){ xdotool mousemove $1 $2; sleep .2; xdotool click ${3:-1}; sleep .4; }
k(){ xdotool key "$@"; sleep .3; }
t(){ xdotool type --delay 30 -- "$1"; sleep .3; }
shot(){ import -window root $W/shots2/$1.png; }
source $W/sh2/lib.sh
sleep .5
source $W/sh2/$1.act
shot $1
