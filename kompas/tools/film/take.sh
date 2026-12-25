#!/bin/bash
# take.sh NAME COMMAND... - films the program's window into rec/NAME.mkv while COMMAND runs. Times of every movement go to rec/NAME.ev, the clock time of the first picture to rec/NAME.t0
cd ~/tmp/kompas-learn; export DISPLAY=:601; n=$1; shift; : > rec/$n.ev; export EVLOG=$PWD/rec/$n.ev
mkfifo rec/$n.q 2>/dev/null; exec 7<>rec/$n.q
nice -n -0 ffmpeg -y -loglevel info -f x11grab -framerate 30 -video_size 1026x792 -draw_mouse 1 -i :601+0,0 -c:v libx264 -preset ultrafast -qp 0 -pix_fmt yuv444p rec/$n.mkv <&7 2>rec/$n.log & F=$!
sleep 2; "$@"; sleep 2; echo q >&7; wait $F; grep -o 'start: [0-9.]*' rec/$n.log | head -1 | cut -d' ' -f2 > rec/$n.t0; cat rec/$n.t0
