# start again after stopping our own EPANET by its noted pid; earlier stills stay
W=$(cd "$(dirname "$0")/.." && pwd); cd "$W"
[ -s run.pid ] && ps -p "$(cat run.pid)" -o args= | grep -q "${W##*/}" && kill "$(cat run.pid)" && sleep 6
bash scripts/start.sh
