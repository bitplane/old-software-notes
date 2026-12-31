# drv.sh ACTION...   run inside tools/box:  tools/box timeout 120 bash ~/work/flash-cad/s/drv.sh ACTION...
# Settings: JOB (default try-flash-cad), D (display, default 260). Work folder W=$HOME/tmp/oc-$JOB (C: = W/hd, D: = W/un).
# start  stop  t:TEXT(+Enter)  y:TEXT(no Enter)  k:KEYS (space separated)  m:DX,DY (relative mouse, +right +down)
# c (left click)  r (right click)  b:X,Y (home mouse top-left, move, click)  s:SECONDS  shot:NAME
# DOSBox-X is continued at the start of each run and paused (SIGSTOP) at the end.
JOB=${JOB:-try-flash-cad}; D=${D:-260}; W=$HOME/tmp/oc-$JOB; export DISPLAY=:$D
SHOP=${SHOP:-~/oldcad-data}
kids() { local p; for p in $(ps -o pid= --ppid "$1"); do echo $p; kids $p; done; }
tree() { [ -f $W/dbx.pid ] && { P=$(cat $W/dbx.pid); [ -d /proc/$P ] && kids $P; }; }
tree | while read p; do kill -CONT $p 2>/dev/null; done
mv_() { local X=$1 Y=$2 dx dy; while [ $X -ne 0 ] || [ $Y -ne 0 ]; do dx=$((X>10?10:(X<-10?-10:X))); dy=$((Y>10?10:(Y<-10?-10:Y))); xdotool mousemove_relative -- $dx $dy; X=$((X-dx)); Y=$((Y-dy)); sleep 0.04; done; }
rep() { local n=$1 k=$2; [ $n -lt 0 ] && { n=$((-n)); k=$3; }; [ $n -gt 0 ] && xdotool key --delay 60 --repeat $n $k; }
for a in "$@"; do v=${a#*:}; case ${a%%:*} in
 start) [ -S /tmp/.X11-unix/X$D ] || { setsid Xvfb :$D -screen 0 1024x768x24 >$W/xvfb.log 2>&1 & echo $! >$W/xvfb.pid; sleep 1.5; }
   cat > $W/flash.conf <<C
[sdl]
autolock=true
output=surface
[dosbox]
machine=svga_s3
memsize=16
[render]
aspect=false
scaler=none
[cpu]
cputype=pentium
cycles=30000
[dos]
int33=false
[autoexec]
mount c $W/hd
mount d $W/un
c:
C
   setsid $SHOP/tools/sandbox --display $D $W -- dosbox-x -conf $W/flash.conf -nomenu >$W/dbx.log 2>&1 & echo $! >$W/dbx.pid; sleep 8; xdotool mousemove 300 200; sleep 1;;
 M) X=${v%,*}; Y=${v#*,}; xdotool key Home; sleep 0.3; n=$(( (X-317+(X>317?4:-4))/8 )); m=$(( (10*(Y-180)+(Y>180?29:-29))/58 )); rep $n Right Left; rep $m Down Up; sleep 0.3;;
 e) xdotool key --delay 150 Return; sleep 0.9;;
 f) xdotool key --delay 150 76; sleep 0.4; xdotool type --delay 110 -- "${v%,*}"; xdotool key --delay 110 Return; sleep 0.3; xdotool type --delay 110 -- "${v#*,}"; xdotool key --delay 110 Return; sleep 0.8;;
 go) v=9; xdotool type --delay 90 -- "cd \\flash!"; xdotool key Return; sleep 1; xdotool type --delay 90 -- "flash!"; xdotool key Return; sleep ${v:-9}; xdotool key --delay 120 Return; sleep 2; xdotool key --delay 120 Escape; sleep 2;;
 t) xdotool type --delay 90 -- "$v"; xdotool key --delay 90 Return; sleep 0.8;;
 y) xdotool type --delay 90 -- "$v"; sleep 0.6;;
 k) for x in $v; do xdotool key --delay 120 $x; sleep 0.5; done;;
 m) mv_ ${v%,*} ${v#*,}; sleep 0.5;;
 b) mv_ -1500 -1500; sleep 0.3; mv_ ${v%,*} ${v#*,}; sleep 0.4; xdotool mousedown 1; sleep 0.25; xdotool mouseup 1; sleep 0.8;;
 c) xdotool mousedown 1; sleep 0.25; xdotool mouseup 1; sleep 0.8;;
 r) xdotool mousedown 3; sleep 0.25; xdotool mouseup 3; sleep 0.8;;
 s) sleep $v;;
 shot) import -window root $W/shots/$v.png;;
 stop) kill $(cat $W/dbx.pid) 2>/dev/null; sleep 1; [ -f $W/xvfb.pid ] && kill $(cat $W/xvfb.pid) 2>/dev/null; sleep 1; rm -f $W/dbx.pid $W/xvfb.pid; exit 0;;
esac; done
sleep 0.3
tree | while read p; do kill -STOP $p 2>/dev/null; done
