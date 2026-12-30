#!/bin/bash
# run.sh TAKE: the whole take, the drawing first and then the three opening cues on the finished drawing
T=2800 $(dirname $0)/go ready.py $1 && T=2800 $(dirname $0)/go film.py $1 02a 13b && T=600 $(dirname $0)/go film.py $1 01a 01c
