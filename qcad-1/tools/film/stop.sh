# stop what start.sh started, by id; "stop.sh all" also stops openbox and Xvfb
W=$(cd "$(dirname "$0")/.." && pwd)
tree() { for c in $(ps -o pid= --ppid $1); do tree $c; done; echo $1; }
[ -f $W/run/qcad.pid ] && kill $(tree $(cat $W/run/qcad.pid)) 2>/dev/null
[ "$1" = all ] && kill $(tree $(cat $W/run/openbox.pid)) $(tree $(cat $W/run/xvfb.pid)) 2>/dev/null
true
