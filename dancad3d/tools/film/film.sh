#!/bin/bash
# film.sh NAME SECONDS < python - runs film steps in the background and writes work/NAME.log
cd ~/tmp/dancad3d-film; cat work/st.py steps/film.py steps/take.py steps/lines.py - > work/$1.in; T=$2 SPEED=1 COLS=4 ./p < work/$1.in > work/$1.log 2>&1; echo DONE >> work/$1.log
