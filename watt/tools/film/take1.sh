export DISPLAY=:379; W=$(cd "$(dirname "$0")/.." && pwd); cd "$W"
[ -f run.pid ] && kill "$(cat run.pid)" 2>/dev/null; sleep 3
bash scripts/start.sh
python3 scripts/part1.py > take/part1.log 2>&1
