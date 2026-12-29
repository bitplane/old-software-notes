# stop what start.sh started, by id (bwrap, then QCad inside it); "stop.sh all" also stops openbox and Xvfb
W=${W:-$HOME/work/qcad-1}
tree() { for c in $(ps -o pid= --ppid $1); do tree $c; done; echo $1; }
[ -f $W/run/qcad.pid ] && kill $(tree $(cat $W/run/qcad.pid)) 2>/dev/null
[ "$1" = all ] && kill $(cat $W/run/openbox.pid) $(cat $W/run/xvfb.pid) 2>/dev/null
true
