# run in the box, after quitting AllyCAD: stop only what x.sh and start.sh started (by id)
W=${ALLY_WORK:-$HOME/work/allycad}
for f in $W/scripts/app.pid $W/scripts/x.pids; do
  [ -f $f ] && tac $f | while read what id; do kill $id 2>/dev/null && echo "stopped $what $id"; done
done
