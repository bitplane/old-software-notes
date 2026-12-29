W=${W:-$HOME/work/solvespace-2}
for f in app openbox xvfb; do [ -f $W/$f.pid ] && kill $(cat $W/$f.pid) 2>/dev/null; sleep 1; done
