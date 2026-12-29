# stop.sh - end the sandbox session (Wine) and the Xvfb and openbox started by start.sh, by id
. "$(dirname "$0")/env.sh"; cd $W
for f in session.pid openbox.pid xvfb.pid; do [ -f $f ] || continue; p=$(cat $f); echo "$f $p $(ps -o args= -p $p | cut -c1-60)"; kill $p 2>/dev/null; sleep 2; done
ps -eo pid,args | grep -E '[o]c-try-pythagoras|[X]vfb :'$DISPNO'|[p]ythagoras\.exe' | cut -c1-90
