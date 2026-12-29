# sourced inside box
W=${W:-$HOME/work/tigercad}; export DISPLAY=:259
tree(){ local p; for p in $(ps -o pid= --ppid $1); do echo $p; tree $p; done; }
pids(){ local r=$(cat $W/sandbox.pid); echo $r; tree $r; }
cont(){ kill -CONT $(pids) 2>/dev/null; }
pause(){ kill -STOP $(pids) 2>/dev/null; }
run(){ printf '%s\n' "$2" > $W/cmd/$1.tmp; rm -f "$W/cmd/$1.log"; mv $W/cmd/$1.tmp $W/cmd/$1.sh; }
x(){ local a op; for a in "$@"; do set -- $a; op=$1; shift
 case $op in
  c) xdotool mousemove $1 $2; sleep 0.2; xdotool mousedown 1; sleep 0.1; xdotool mouseup 1;;
  r) xdotool mousemove $1 $2; sleep 0.2; xdotool mousedown 3; sleep 0.1; xdotool mouseup 3;;
  d) xdotool mousemove $1 $2 click --repeat 2 --delay 120 1;;
  m) xdotool mousemove $1 $2;;
  drag) xdotool mousemove $1 $2; sleep 0.2; xdotool mousedown 1; sleep 0.2; xdotool mousemove $((($1+$3)/2)) $((($2+$4)/2)); sleep 0.2; xdotool mousemove $3 $4; sleep 0.2; xdotool mouseup 1;;
  k) xdotool key $*;;
  t) xdotool type --delay 40 -- "${a#t }";;
  w) sleep $1;;
  s) import -window root $W/shots/$1.png;;
 esac; sleep 0.3
done; }
xy(){ x "k x" "w 0.3" "t $*" "k Return"; }           # reference point, relative to origin
org(){ xy "$*"; x "k o"; }                            # move origin by dx dy
ln(){ xy "$*"; x "k l"; }                             # line from origin to origin+d
new(){ x "k Escape" "k Escape" "k ctrl+n" "w 1.5"; }
saveas(){ x "k alt+f" "w 0.4" "k a" "w 1.2" "k End" "k shift+Home" "t $1" "k Return" "w 1.5"; }
menu(){ x "c $1 37" "w 0.5"; }
dxf(){ x "k alt+f" "w 0.4" "k d" "w 1.2" "k End" "k shift+Home" "t $1" "k Return" "w 1.2"; }
both(){ saveas "$1.tgc"; x "k z" "w 0.8" "s d_$1"; dxf "$1.dxf"; }
style(){ x "k alt+s" "w 0.3" "k s" "w 0.3" "k d" "w 0.8"; local c; for c in "$@"; do x "c $c"; done; x "c 601 469" "w 0.5"; }
sub(){ local a; for a in "$@"; do x "k $a" "w 0.3"; done; }
close(){ x "k Escape" "k Escape" "k ctrl+F4" "w 0.8"; }
paste_at(){ xy "$*"; x "k ctrl+v" "w 0.5" "k Escape" "k Escape"; }
txt(){ sub alt+d t; x "w 0.5" "t $*" "k Return" "w 0.5"; }
rdrag(){ xdotool mousemove $1 $2; sleep 0.2; xdotool mousedown 3; sleep 0.2; xdotool mousemove $((($1+$3)/2)) $((($2+$4)/2)); sleep 0.2; xdotool mousemove $3 $4; sleep 0.3; xdotool mouseup 3; sleep 0.8; }
