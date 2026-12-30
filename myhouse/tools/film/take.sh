#!/bin/bash
# in the box: take.sh NAME  - fresh program, new project, then the whole drawing
W=$(dirname "$(dirname "$(readlink -f "$0")")"); export DISPLAY=:368
P="$W/wp/drive_c/users/user/Documents/DesignSoft/myHouse Demo/9.00/PROJECT"
ls "$P" | grep -i xls
bash $W/t/stop.sh >/dev/null; bash $W/t/start.sh >/dev/null
bash $W/t/d.sh t0 c:637,407 s:15 c:384,188 s:8 c:994,19 s:4
for w in $(xdotool search --onlyvisible --name Biblio); do xdotool windowmove $w 1150 640; done
bash $W/t/d.sh t1 s:2 k:F6 s:2
NOMY=${NOMY:-314} timeout 2400 python3 -I $W/t/take.py $W/take/$1
echo "EXIT $?"
