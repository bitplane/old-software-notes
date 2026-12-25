#!/bin/bash
# cmp.sh NAME... : program's screen beside our picture
cd ~/tmp/cycas-learn/svg
for i in "$@"; do python3 ../tools/cycas.py --quiet --svg --view -14.147,-11.6,14.1,11.64 ../mydraw/$i | grep '!'; python3 ../tools/svgpng.py $i.svg; convert ../shots/S$i.png $i.png -resize 60% +append p_$i.png; done
convert $(for i in "$@"; do echo p_$i.png; done) -append t.png
