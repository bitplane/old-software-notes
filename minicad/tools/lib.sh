export DISPLAY=:175; cd $HOME/work/minicad
mv_(){ xdotool mousemove $1 $2; sleep 0.4; }
c(){ mv_ $1 $2; xdotool mousedown 1; sleep 0.15; xdotool mouseup 1; sleep ${3:-1}; }
dc(){ mv_ $1 $2; xdotool click --repeat 2 --delay 120 1; sleep ${3:-2}; }
m(){ mv_ $1 $2; sleep ${3:-0.6}; }
k(){ xdotool key --delay 100 "$@"; sleep 1; }
t(){ xdotool type --delay 70 -- "$1"; sleep 0.8; }
drag(){ mv_ $1 $2; xdotool mousedown 1; sleep 0.6; xdotool mousemove $(( ($1+$3)/2 )) $(( ($2+$4)/2 )); sleep 0.3; xdotool mousemove $3 $4; sleep 0.5; xdotool mouseup 1; sleep 1.2; }
fly(){ mv_ $1 $2; xdotool mousedown 1; sleep 1.2; xdotool mousemove $3 $(($2+4)); sleep 0.5; xdotool mouseup 1; sleep 1.2; }
snap(){ import -window root -crop 765x500+0+40 +repage shots/q_$1.png; }
full(){ import -window root shots/q_$1.png; }
sheet(){ montage -label %t -pointsize 18 $(ls -tr shots/q_*.png) -tile 2x -geometry ${2:-765x500}+3+3 shots2/$1.png; }
clear_(){ k ctrl+a; k Delete; }
arrow(){ c 836 81; }
rm -f shots/q_*.png
home(){ arrow; c 99 529 1; c 80 529 2; }
crop(){ import -window root -crop 745x470+0+60 +repage shots/q_$1.png; }
sheetc(){ montage -label %t -pointsize 22 $(ls -tr shots/q_*.png) -tile 2x -geometry 596x376+3+3 shots2/$1.png; }
reset(){ arrow; k ctrl+a; k Delete; c 99 529 1; c 80 529 2; }
tool(){ c 79 11 1; c 114 $1 ${2:-2}; }
two(){ c 836 147; c 150 180; c 300 300; c 836 169; c 250 230; c 400 370; arrow; k ctrl+a; }
