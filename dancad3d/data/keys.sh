# keys.sh SHOT KEY... - in the box: presses the keys (xdotool names; sleep:N waits) and takes a picture work/SHOT.png
W=~/work/dancad3d; cd $W; export DISPLAY=:544; s=$1; shift
for k in "$@"; do case $k in sleep:*) sleep ${k#sleep:};; type:*) xdotool type --delay 120 -- "${k#type:}"; sleep .5;; *) xdotool keydown $k; sleep .08; xdotool keyup $k; sleep .6;; esac; done
sleep 1.5; import -window root -crop 1440x800+0+0 work/$s.png
