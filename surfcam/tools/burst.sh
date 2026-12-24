#!/bin/bash
# burst.sh "m words before" "m words that start it" - on the other computer: do the words, then 12 quick pictures, one montage
cd ~/tmp/surfcam-learn; export PATH=$PWD/tools:$PATH DISPLAY=:351; m $1; m $2 & P=$!
for i in $(seq -w 12); do import -window root -resize 512x PNG8:shots/b$i.png; date +%S.%N | cut -c1-6; sleep ${D:-.3}; done; wait $P
montage shots/b[01][0-9].png -tile 4x -geometry 340x+2+2 PNG8:shots/out.png
