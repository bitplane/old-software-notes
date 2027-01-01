#!/bin/bash
# batch.sh bN LASTNAME : type "take bN.uucm" at the open console and wait for the last drawing
J=~/work/ultradesign; export DISPLAY=:479
python3 -B -I $J/amiga/drive.py 479 "@take $1.uucm" Return
for i in $(seq 140); do [ -f "$J/UD_Disk1/$2.uvw.info" ] && break; sleep 1; done
sleep 3; import -window root $J/amiga/shots/$1.png; [ -f "$J/UD_Disk1/$2.uvw" ] && echo "$1 done after $i s" || echo "$1: $2 missing"
