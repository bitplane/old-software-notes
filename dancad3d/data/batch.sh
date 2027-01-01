#!/bin/bash
# batch.sh K name... - in the box: makes the drawings, then opens them again in a fresh PC with a picture each
W=~/work/dancad3d; cd $W; k=$1; shift
python3 -B -I work/gen.py make B$k "$@" && FLAG=$W/c/DC25/ASCII/DONEB$k.ASC bash work/run.sh B$k done || { echo make failed; exit 1; }
python3 -B -I work/gen.py open O$k "$@" && bash work/run.sh O$k $(IFS=,; echo "$*"),end$k || echo open failed
