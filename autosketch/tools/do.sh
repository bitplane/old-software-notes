# usage: do.sh NAME  -- resumes the program, runs sh/NAME.act, shoots shots/NAME.png, pauses it
W=~/work/autosketch-data; export DISPLAY=:230
tree(){ local p; echo $1; for p in $(pgrep -P $1); do tree $p; done; }
PIDS=$(tree $(cat $W/app.pid)); kill -CONT $PIDS 2>/dev/null
pause(){ kill -STOP $(tree $(cat $W/app.pid)) 2>/dev/null; }
trap pause EXIT
trap 'exit 1' TERM INT
c(){ xdotool mousemove $1 $2; sleep .25; xdotool click ${3:-1}; sleep .7; }
k(){ xdotool key "$@"; sleep .5; }
t(){ xdotool type --delay 40 "$1"; sleep .4; }
shot(){ import -window root $W/shots/$1.png; }
sleep .5
source $W/sh/$1.act
shot $1
