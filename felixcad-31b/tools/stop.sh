# stops only what start.sh started, by process id (inside the box)
W=$(cd "$(dirname "$0")/.." && pwd)
for f in sandbox openbox xvfb; do [ -f $W/$f.pid ] && kill $(cat $W/$f.pid) 2>/dev/null; sleep 1; done
