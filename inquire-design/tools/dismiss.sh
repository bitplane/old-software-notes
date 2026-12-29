#!/bin/bash
# dismiss.sh : if the registration reminder is up, press Continue (the two buttons swap places)
export DISPLAY=:121
cd ~/work/inquire-design
xdotool search --onlyvisible --name "Reminder" >/dev/null 2>&1 || exit 0
import -window root -crop 100x14+527+562 +repage /dev/shm/rem121.png
d=$(compare -metric AE -fuzz 10% /dev/shm/rem121.png scripts/continue-left.png null: 2>&1)
if [ "${d%% *}" -lt 60 ] 2>/dev/null; then bash scripts/x.sh "c 576 568" "w 1"; else bash scripts/x.sh "c 703 568" "w 1"; fi
echo "reminder dismissed (diff $d)"
