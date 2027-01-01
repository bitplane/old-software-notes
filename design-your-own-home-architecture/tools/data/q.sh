# q.sh FILE [TIMEOUT] : run a step file, wait for it, pause MAME
W=~/work/dyoh-arch; m=$(cat $W/cfg/mame.pid); [ "$(cat /proc/$m/comm)" = mame ] || exit 1
trap 'kill -STOP $m' EXIT
rm -f $W/cfg/done.txt $W/cfg/ack.txt; cp $1 $W/cfg/q.tmp; mv $W/cfg/q.tmp $W/cfg/q.txt; kill -CONT $m; t0=$(date +%s)
while [ ! -f $W/cfg/done.txt ] && [ $(( $(date +%s)-t0 )) -lt ${2:-150} ] && [ -d /proc/$m ]; do sleep 0.4; done
cat $W/cfg/done.txt 2>/dev/null; head -c 600 $W/cfg/ack.txt 2>/dev/null; echo "took $(( $(date +%s)-t0 ))s"
