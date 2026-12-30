W=~/work/design-your-own-home-architecture; m=$(cat $W/cfg/mame.pid)
if [ "$(cat /proc/$m/comm 2>/dev/null)" = mame ]; then echo exit > $W/cfg/q.txt; kill -CONT $m
 for i in $(seq 40); do [ "$(cat /proc/$m/comm 2>/dev/null)" = mame ] || break; sleep 0.5; done
 [ "$(cat /proc/$m/comm 2>/dev/null)" = mame ] && kill $m && echo killed; fi
rm -f $W/cfg/mame.pid; cat $W/cfg/mame.log | tail -5
