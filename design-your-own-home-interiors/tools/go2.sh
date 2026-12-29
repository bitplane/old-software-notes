# go2.sh FILE : run the steps in FILE, pause MAME afterwards
W=$HOME/work/dyoh-int; . $W/scripts/pid.sh; P=$(mpid); [ -n "$P" ] || { echo no MAME; tail -3 $W/cfg/mame.log; exit 1; }
trap 'kill -STOP $P 2>/dev/null' EXIT; trap 'exit 1' TERM INT
N=$(date +%s%N); { echo "#seq $N"; cat "$1"; } > $W/cfg/steps.tmp; mv $W/cfg/steps.tmp $W/cfg/steps.txt; kill -CONT $P
while [ "$(cat $W/cfg/done.txt)" != $N ] && [ -d /proc/$P ]; do sleep 0.3; done; tail -${LOG:-6} $W/cfg/auto.log
