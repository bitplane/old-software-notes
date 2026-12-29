# quit my own MAME (it writes the disks back)
W=$HOME/work/dyoh-int; . $W/scripts/pid.sh; P=$(mpid)
if [ -n "$P" ]; then printf '#seq %s\nexit\n' $(date +%s%N) > $W/cfg/steps.txt; kill -CONT $P
 for i in 1 2 3 4 5 6 7 8 9 10 11 12; do sleep 0.5; [ -d /proc/$P ] || break; done; [ -d /proc/$P ] && kill $P; fi; true
