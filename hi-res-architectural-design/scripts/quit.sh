# stop this job's MAME (writes changed disks back)
W=$HOME/work/hires-arch
[ -f $W/cfg/real.pid ] && kill -CONT $(cat $W/cfg/real.pid) 2>/dev/null
bash $W/scripts/stop.sh
rm -f $W/cfg/real.pid
