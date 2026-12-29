#!/bin/bash
# make.sh record | cut | copy    (run from the workshop folder; record about 20 minutes on a busy machine, cut about 5)
B=~/work/real-3d; J=$B/amiga; P=~/oldcad-data/programs/real-3d/new/film
case $1 in
record) tools/box timeout 3000 bash -c "bash $J/go.sh; python3 $J/film.py film" > $J/film.log 2>&1; tools/box timeout 30 bash $J/stop.sh; tail -3 $J/film.log;;
cut) python3 $B/say.py && timeout 1500 nice -n 10 python3 $B/edit.py;;
copy) cp $B/real-3d.mp4 $B/narration.txt $P/;;
esac
