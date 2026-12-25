#!/bin/bash
# take.sh NAME - empties the drawing folder, starts the PC afresh and records the whole film's work as rec/NAME
cd ~/tmp/cc-surveyor-film; ./r "mkdir -p old-$1; for f in FIELD.CCC FIELD.LAY FIELD.SET FIELD.DXF; do [ -e c/LAND/\$f ] && mv c/LAND/\$f old-$1/; done; [ -e c/CC/FIELD.PLF ] && mv c/CC/FIELD.PLF old-$1/; ls c/LAND; mkdir -p rec"
./up 'cd CC;COGO' > /dev/null; { echo "NAME='$1'"; cat drive.txt; } > work/run/film.txt; T=700 SPEED=${SPEED:-1} timeout 720 ./p < work/run/film.txt > work/take-$1.log 2>&1; echo finished >> work/take-$1.log
