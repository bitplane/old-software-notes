W=$HOME/work/dyoh-land
[ -f $W/cfg/mame.pid ] && m=$(cat $W/cfg/mame.pid) && [ "$(cat /proc/$m/comm 2>/dev/null)" = mame ] && {
  kill -CONT $m; echo exit > $W/cfg/cmd.txt
  for i in $(seq 20); do [ "$(cat /proc/$m/comm 2>/dev/null)" = mame ] || break; sleep 0.5; done
  [ "$(cat /proc/$m/comm 2>/dev/null)" = mame ] && kill $m; }
rm -f $W/cfg/mame.pid
true
