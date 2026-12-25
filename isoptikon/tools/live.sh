cd ~/tmp/isoptikon-learn; export BOX=free PATH=$HOME/tmp/isoptikon-learn/tools:$PATH DISPLAY=:651
grab(){ timeout 20 ffmpeg -y -loglevel error -f x11grab -framerate 60 -video_size 815x770 -i :651+0,22 -t 4 -c:v ffv1 check/live/$1.mkv; }
count(){ echo "$1: $(ffmpeg -loglevel error -i check/live/$1.mkv -vf crop=540:600:235:110 -f framemd5 - | grep -v '^#' | awk '{print $NF}' | uniq | wc -l) different pictures in 4 s"; }
fresh
iso new "CV:Real a = 2, b = 1.5; Point Oval(Real t) = (a*cos(t), b*sin(t));|0|2*pi|48|10|" w:.5 Select K:6,5 w:1 KK:0,1.5 w:.6 px:73,377 k:End k:shift+Home t:0.05 px:40,72 w:.3 wide:l0
xdotool mousemove 79 353 mousedown 1; grab hold; xdotool mouseup 1; count hold; iso wide:l1
(xdotool mousemove 79 353 click --repeat 36 --delay 100 1) & grab clicks; wait; count clicks; iso wide:l2
(xdotool mousemove 79 353 mousedown 1; for i in $(seq 60); do xdotool mousemove $((70+i%18)) 353; sleep .05; done; xdotool mouseup 1) & grab wiggle; wait; count wiggle; iso wide:l3
cd shots; montage l0.png l1.png l2.png l3.png -crop 815x770+0+0 +repage -tile 2x -geometry +2+2 PNG8:q.png; nap; echo done
