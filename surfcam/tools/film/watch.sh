#!/bin/bash
# watch.sh N GAP COLUMNS SCENE... - on brett: plays scenes while taking N pictures GAP seconds apart
cd ~/tmp/surfcam-film; n=$1 g=$2 c=$3; shift 3; mkdir -p work/f
( for i in $(seq 1 $n); do import -display :351 -window root -crop 912x640+112+110 +repage -resize 300x PNG8:work/f/$(printf %03d $i).png; sleep $g; done ) & timeout 160 python3 film/sc.py "$@"; wait
montage -label %t $(for i in $(seq 1 $n); do printf 'work/f/%03d.png ' $i; done) -tile ${c}x -geometry +2+2 PNG8:work/f.png
