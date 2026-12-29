#!/bin/bash
# drv.sh ACTION...  (run inside the box). Display 261. The emulator is paused when the script ends.
W=$HOME/work/home-plan-dos; export DISPLAY=:261; SHOP=~/oldcad-data
dbpid(){ local q="$(cat $W/dbx.pid 2>/dev/null)" p n; while [ -n "$q" ]; do n=""; for p in $q; do [ "$(cat /proc/$p/comm 2>/dev/null)" = dosbox-x ] && { echo $p; return; }; n="$n $(pgrep -P $p)"; done; q=$(echo $n); done; }
P=$(dbpid); [ -n "$P" ] && kill -CONT $P
for a in "$@"; do v=${a#*:}; case ${a%%:*} in
 start) [ -S /tmp/.X11-unix/X261 ] || { setsid Xvfb :261 -screen 0 1024x768x24 >$W/xvfb.log 2>&1 & echo $! >$W/xvfb.pid; sleep 1; }
   cat > $W/conf/$v.conf <<C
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
cycles=40000
[parallel]
parallel1=file file:$W/lpt1.prn
[autoexec]
mount c $W/hd/$v
mount d $W/un
c:
C
   setsid $SHOP/tools/sandbox --display 261 $W -- dosbox-x -conf $W/conf/$v.conf -nomenu >$W/dbx.log 2>&1 & echo $! >$W/dbx.pid; sleep 5; xdotool mousemove 300 200; P=$(dbpid);;
 t) xdotool type --delay 90 -- "$v"; xdotool key --delay 90 Return; sleep 0.7;;
 y) xdotool type --delay 90 -- "$v"; sleep 0.5;;
 del) xdotool key --repeat 20 --repeat-delay 120 Delete; sleep 1;;
 k) for x in $v; do case $x in KP_6) x=85;; KP_4) x=83;; KP_2) x=88;; KP_8) x=80;; KP_Multiply) x=63;; esac; xdotool key --delay 90 $x; sleep 0.25; done;;
 m) for i in 1 2 3 4 5 6 7 8; do xdotool mousemove_relative -- -150 -150; sleep 0.05; done; sleep 0.3; X=${v%,*}; Y=$((2*${v#*,})); while [ $X -gt 0 ] || [ $Y -gt 0 ]; do dx=$((X>20?20:X)); dy=$((Y>20?20:Y)); xdotool mousemove_relative -- $dx $dy; X=$((X-dx)); Y=$((Y-dy)); sleep 0.03; done; sleep 0.4;;
 d) X=${v%,*}; Y=${v#*,}; SX=1; SY=1; [ $X -lt 0 ] && { SX=-1; X=$((-X)); }; [ $Y -lt 0 ] && { SY=-1; Y=$((-Y)); }; while [ $X -gt 0 ] || [ $Y -gt 0 ]; do dx=$((X>10?10:X)); dy=$((Y>10?10:Y)); xdotool mousemove_relative -- $((dx*SX)) $((dy*SY)); X=$((X-dx)); Y=$((Y-dy)); sleep 0.03; done; sleep 0.4;;
 c) xdotool mousedown 1; sleep 0.2; xdotool mouseup 1; sleep 0.6;;
 r) xdotool mousedown 3; sleep 0.2; xdotool mouseup 3; sleep 0.6;;
 s) sleep $v;;
 shot) import -window root $W/shots/$v.png;;
 stop) [ -n "$P" ] && kill $P; kill $(cat $W/dbx.pid) 2>/dev/null; P=""; sleep 1;;
esac; done
[ -n "$P" ] && kill -STOP $P
true
