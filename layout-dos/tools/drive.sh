# drive.sh ACTION...  run as: tools/box timeout 90 bash drive.sh ...  Settings: W (work folder), D (display), SHOP (workshop)
# start:NAME[:args] t:TEXT(+Enter) y:TEXT k:"KEYS" m:X,Y  c: r: mc:(middle) s:SEC shot:NAME stop quit
W=${W:-$HOME/work/layout-dos}; D=${D:-262}; SHOP=${SHOP:-$(cd "$(dirname "$0")/../../../../.." && pwd)}; export DISPLAY=:$D; mkdir -p $W/conf $W/shots $W/prn $W/un
dbx() { local p c; p=$(cat $W/dbx.pid 2>/dev/null) || return; find_c() { for c in $(cat /proc/$1/task/$1/children 2>/dev/null); do [ "$(cat /proc/$c/comm)" = dosbox-x ] && echo $c; find_c $c; done; }; find_c $p; }
P=$(dbx); [ -n "$P" ] && kill -CONT $P
pause() { P=$(dbx); [ -n "$P" ] && kill -STOP $P; }
trap pause EXIT; trap 'exit 1' TERM INT
for a in "$@"; do v=${a#*:}; case ${a%%:*} in
 start) n=${v%%:*}; args=""; [[ $v == *:* ]] && args=${v#*:}
   [ -S /tmp/.X11-unix/X$D ] || { setsid Xvfb :$D -screen 0 800x600x24 >$W/xvfb.log 2>&1 & echo $! >$W/xvfb.pid; sleep 1; }
   cat > $W/conf/$n.conf <<C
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
cycles=20000
[parallel]
parallel1=file file:$W/prn/$n.prn timeout:4000
[autoexec]
mount c $W/hd/$n
mount d $W/un
c:
$args
C
   setsid $SHOP/tools/sandbox --display $D $W -- dosbox-x -conf $W/conf/$n.conf -nomenu >$W/dbx.log 2>&1 & echo $! >$W/dbx.pid; sleep 4; xdotool mousemove 300 200;;
 e) xdotool type --delay 110 -- "$v"; sleep 0.3; xdotool key --delay 110 Return; sleep 0.8;;
 t) xdotool type --delay 60 -- "$v"; sleep 0.2; xdotool key --delay 80 Return; sleep 0.6;;
 y) xdotool type --delay 60 -- "$v"; sleep 0.5;;
 k) for x in $v; do xdotool key --delay 90 $x; sleep 0.35; done;;
 m) xdotool mousemove_relative -- -1500 -1500; sleep 0.3; X=${v%,*}; Y=${v#*,}; while [ $X -gt 0 ] || [ $Y -gt 0 ]; do dx=$((X>20?20:X)); dy=$((Y>20?20:Y)); xdotool mousemove_relative -- $dx $dy; X=$((X-dx)); Y=$((Y-dy)); sleep 0.02; done; sleep 0.4;;
 n) x=${v%,*}; key=${v#*,}; for i in $(seq $x); do xdotool key $key; sleep 0.07; done; sleep 0.4;;
 c) xdotool mousedown 1; sleep 0.2; xdotool mouseup 1; sleep 0.6;;
 r) xdotool mousedown 3; sleep 0.2; xdotool mouseup 3; sleep 0.6;;
 mc) xdotool mousedown 2; sleep 0.2; xdotool mouseup 2; sleep 0.6;;
 s) sleep $v;;
 shot) sleep 0.4; import -window root $W/shots/$v.png;;
 sheet) # sheet:OUT:a,b,c  -> contact sheet
   o=${v%%:*}; l=""; for f in $(echo ${v#*:} | tr , ' '); do l="$l -label $f $W/shots/$f.png"; done; montage $l -tile 2x -geometry 640x480+3+3 -pointsize 18 $W/shots/$o.png;;
 stop) P=$(dbx); [ -n "$P" ] && { kill -CONT $P; kill $P; }; sleep 1;;
 quit) P=$(cat $W/xvfb.pid); kill $P; sleep 0.5;;
esac; done
