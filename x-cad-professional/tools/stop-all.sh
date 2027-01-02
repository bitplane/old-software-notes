# stop-all.sh : continue anything paused under this job's two saved ids, then stop it
W=$(cd "$(dirname "$0")" && pwd)
tree(){ echo "$1"; for c in $(ps -o pid= --ppid "$1"); do tree "$c"; done; }
P=$(tree "$(cat "$W/fsuae.pid")"); X=$(cat "$W/xvfb.pid")
kill -CONT $P 2>/dev/null; kill $P 2>/dev/null; sleep 3; kill "$X" 2>/dev/null; sleep 2
for p in $P $X; do ps -o pid=,stat=,comm= -p "$p"; done
echo "saved ids: $X $(echo $P)"
