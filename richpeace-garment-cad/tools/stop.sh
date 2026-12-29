# in the box: stop the program (the last "run" sandbox we started), by process id
W=$HOME/work/richpeace-garment-cad
p=$(grep '^run ' $W/pids | tail -1 | cut -d' ' -f2)
[ -n "$p" ] && ps -o args= -p $p | grep -q "display 112" && kill $p
sleep 2
