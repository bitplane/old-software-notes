# host: SHOP=<workshop> bash mk.sh WORK : speak the lines and cut WORK/rec.avi into WORK/out/3d-zeichnen-atari.mp4
W=${1:?work folder}; cd $W || exit 1
nice python3 scripts/voices.py script.txt voice > voices.log 2>&1 || { tail voices.log; exit 1; }
nice -n 10 timeout 580 python3 scripts/cut.py $W $W/out/3d-zeichnen-atari.mp4
