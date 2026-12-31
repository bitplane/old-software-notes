W=${W:-~/work/qcad-1-data}
tree() { for c in $(ps -o pid= --ppid $1); do tree $c; done; echo $1; }
[ -f $W/run/qcad.pid ] && kill -$1 $(tree $(cat $W/run/qcad.pid)) 2>/dev/null; true
