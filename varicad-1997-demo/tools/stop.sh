# stop only what these scripts started, by process id.  stop.sh [all]  (all: the display too)
. "$(dirname "$0")/env.sh"
L="vc setup"; [ "$1" = all ] && L="vc setup openbox xvfb"
for n in $L; do
  p=$(cat $J/$n.pid 2>/dev/null) || continue
  if [ -d /proc/$p ] && tr '\0' ' ' </proc/$p/cmdline | grep -qE "$J|openbox|Xvfb :$D"; then kill $p && echo stopped $n $p; sleep 2; fi
  rm -f "$J/$n.pid"
done
