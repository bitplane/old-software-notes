#!/bin/bash
# take.sh NAME FILE.py - on the emulator machine: starts the display, films it into rec/NAME.mkv (60 pictures a second, no loss) while FILE.py works. Times of every step go to rec/NAME.ev, the clock time of the first picture to rec/NAME.t0
cd ~/tmp/freecad-1-learn; tools/up; export DISPLAY=:631 HAND=1; R=~/tmp/freecad-1-film/rec; mkdir -p $R; n=$1; : > $R/$n.ev; export EVLOG=$R/$n.ev
rm -f $R/$n.q; mkfifo $R/$n.q; exec 7<>$R/$n.q
nice ffmpeg -y -loglevel info -f x11grab -framerate 60 -video_size 1450x1000 -draw_mouse 1 -i :631+0,0 -t 1500 -c:v libx264 -preset ultrafast -qp 0 -pix_fmt yuv444p $R/$n.mkv <&7 2>$R/$n.log & F=$!
sleep 1; timeout 1400 python3 -u $2 ${@:3} 2>&1 | tee $R/$n.out; sleep 1; echo q >&7; sleep 3; kill -INT $F 2>/dev/null; wait $F; grep -o 'start: [0-9.]*' $R/$n.log | head -1 | cut -d' ' -f2 > $R/$n.t0; cat $R/$n.t0; ls -la $R/$n.mkv
