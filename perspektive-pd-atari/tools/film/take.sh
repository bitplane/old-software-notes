#!/bin/bash
# take.sh NAME [LASTCUE]
W=~/work/perspektive-pd-atari; cd $W; [ "$2" ] || rm -f c/BARN5.PER c/YARD.PER c/YARD.CAD
./x.sh stop; if [ "$2" ]; then ./x.sh start; else ./x.sh start desk; fi
~/oldcad-data/tools/box timeout 1100 nice -n 0 python3 -B ~/oldcad-data/programs/perspektive-pd-atari/new/film/tools/perform.py $W/wav $W/$1 $2
