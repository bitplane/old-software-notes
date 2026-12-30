# rehearsal steps: tools/box bash d.sh 'c X Y; k Return; t "text"; shot a'
export DISPLAY=:349; J=~/work/setra-piste; [ -d $J ] || J=~/work/setra-piste
shot(){ import -window root $J/shots/$1.png; }
DX=$(( $(xdotool search --onlyvisible --name '^Piste' getwindowgeometry | sed -n 's/.*Position: \([0-9]*\),.*/\1/p' | head -1) - 5 ))
DY=$(( $(xdotool search --onlyvisible --name '^Piste' getwindowgeometry | sed -n 's/.*Position: [0-9]*,\([0-9]*\) .*/\1/p' | head -1) - 43 ))   # all y were read with the window at 43
# wait until Piste.exe is idle
rd(){ python3 $J/tools/idle.py ${1-0.4}; }
c(){ xdotool mousemove $(($1+DX)) $(($2+DY)) sleep 0.2 click ${3-1}; rd; }
k(){ for i in "$@"; do xdotool key $i; rd; done; }
t(){ xdotool type --delay 60 -- "$1"; sleep 0.4; }
l(){ for i in "$@"; do t "$i"; k Return; done; }
w(){ for i in $(xdotool search --onlyvisible --name '.'); do echo "$(xdotool getwindowname $i) $(xdotool getwindowgeometry $i | tail -2 | tr '\n' ' ')"; done | grep -v '^Openbox'; }
f(){ xdotool mousemove $(($1+DX)) $(($2+DY)) sleep 0.2 click --repeat 2 --delay 90 1; sleep 0.4; k End shift+Home; t "$3"; }
new(){ k ctrl+n; for i in $(seq 1 $1); do xdotool key Down; sleep 0.3; done; k Return; rd 1; t "C:\\routes\\$2"; k Return; rd; k Return; rd 1.5; }
op(){ k ctrl+o; for i in $(seq 1 $1); do xdotool key Down; sleep 0.3; done; k Return; rd 1; t "C:\\routes\\$2"; k Return; rd 1.5; }
fin(){ c 28 37; c 40 90; rd 1; }
eval "$1"
