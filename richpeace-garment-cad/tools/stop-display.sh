# in the box: stop the program, then our openbox and Xvfb on :112, by process id
W=$HOME/work/richpeace-garment-cad
bash $W/scripts/stop.sh
for n in openbox Xvfb; do
  p=$(grep "^$n \|^${n,,} " $W/pids | tail -1 | cut -d' ' -f2)
  [ -n "$p" ] && ps -o args= -p $p | grep -qi "^$n" && kill $p
done
sleep 2
ps -eo pid,args | grep -E 'X112|:112|RP-DGS|oc-try-richpeace' | grep -v 'grep\|stop-display' | cut -c1-120
