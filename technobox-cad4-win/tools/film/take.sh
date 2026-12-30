#!/bin/bash
# take.sh [DIR]: CAD4 is open on the empty Blatt1 (reset.sh); record the whole take into DIR (default take2).
W=$(dirname "$(dirname "$(readlink -f "$0")")"); export W
timeout 1500 python3 $W/tools/film.py $W/${1:-take2} > $W/take.log 2>&1
echo finished $? >> $W/take.log
