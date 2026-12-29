# sourced inside the box by every driving script. x ...: c X Y | r X Y | d X Y | m X Y | drag x1 y1 x2 y2 | k KEYS | t TEXT | w SECS | s NAME
W=${W:-$HOME/work/anim8or}; export DISPLAY=:${A8_DISPLAY:-258}
tree() { local p; echo $1; for p in $(ps -o pid= --ppid $1); do tree $p; done; }
cont() { [ -f $W/sandbox.pid ] && kill -CONT $(tree $(cat $W/sandbox.pid)) $(cat $W/xvfb.pid) 2>/dev/null; true; }
freeze() { [ -f $W/sandbox.pid ] && kill -STOP $(tree $(cat $W/sandbox.pid)) $(cat $W/xvfb.pid) 2>/dev/null; true; }
run() { printf '%s\n' "$2" > $W/cmd/$1.tmp; mv $W/cmd/$1.tmp $W/cmd/$1.sh; }
a8() { run a8 "cd \$WINEPREFIX/drive_c/Anim8or && LIBGL_ALWAYS_SOFTWARE=1 GALLIUM_DRIVER=llvmpipe exec wine explorer /desktop=cad,1024x768 Anim8or.exe $1"; }
wq() { rm -f $W/cmd/wq.log; run wq "wine \$HOME/../t/wins.exe ${1:-win} > \$HOME/../wq.txt 2>\$HOME/../wq.err; echo done"; for i in $(seq 40); do grep -q done $W/cmd/wq.log 2>/dev/null && break; sleep 0.3; done; cat $W/wq.txt | tr -d '\r'; }
x() { local a op; for a in "$@"; do set -- $a; op=$1; shift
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
# cmd ID : send a menu command (IDs in menus.txt); shot NAME; wqc: the window list, short
wm() { rm -f $W/cmd/wm.log; run wm "wine \$HOME/../t/wins.exe cmd $1; echo done"; for i in $(seq 40); do grep -q done $W/cmd/wm.log 2>/dev/null && break; sleep 0.2; done; sleep 0.8; }
# dl [ID=text | ID]... : set fields / press buttons of the open dialog; dl alone prints its controls
dl() { rm -f $W/cmd/dl.log; local a s=""; for a in "$@"; do s="$s '$a'"; done; run dl "wine \$HOME/../t/wins.exe dlg $s > \$HOME/../dl.txt 2>/dev/null; echo done"; for i in $(seq 40); do grep -q done $W/cmd/dl.log 2>/dev/null && break; sleep 0.2; done; sleep 0.3; tr -d '\r' < $W/dl.txt; }
saveas() { wm 105; x "w 1"; x "t C:\\a8\\$1.an8" "k Return" "w 1.5"; if dl | grep -q "already exists"; then dl 6 >/dev/null; x "w 1"; fi; }
nodlg() { local i; for i in 1 2 3; do dl | grep -q "^no dialog" && return; dl | head -c 200; dl | grep -q "Just so" && dl 1 >/dev/null || dl 2 >/dev/null; x "w 0.5"; done; }
restart() { rm -f $W/cmd/k.log; run k "wineserver -k; echo done"; sleep 2; a8; sleep 8; wq max >/dev/null; sleep 2; }
